#include "dh.h"

// 1. Chia lay du nhi phan: tinh x % p (chia tung bit tu cao xuong thap)
uint512_t mod_u512(const uint512_t &x, const uint512_t &p)
{
    uint512_t rem;
    if (is_zero(p))
        return rem; // Tranh chia cho 0
    if (x < p)
        return x;

    for (int i = 511; i >= 0; i--)
    {
        int overflow_bit = get_bit(rem, 511); // Giu bit cao nhat phong truong hop p lon hon 2^511
        rem = rem << 1;
        if (get_bit(x, i) == 1)
            set_bit(rem, 0);

        if (overflow_bit == 1)
        {
            // Gia tri thuc la 2^512 + rem, tru di p bang cach cong (2^512 - p)
            uint512_t inv_p;
            for (size_t j = 0; j < 8; j++)
                inv_p.digits[j] = ~p.digits[j];
            uint512_t one;
            one.digits[0] = 1;
            rem = rem + (inv_p + one);
        }
        else if (rem >= p)
        {
            rem = rem - p;
        }
    }
    return rem;
}

// 2. Cong mo-dun chong tran: tinh (x + y) % p
uint512_t add_mod(const uint512_t &x, const uint512_t &y, const uint512_t &p)
{
    uint512_t a = mod_u512(x, p);
    uint512_t b = mod_u512(y, p);
    uint512_t p_minus_b = p - b;
    if (a >= p_minus_b)
        return a - p_minus_b; // Tuong duong (a + b) - p nhung khong tran 512-bit
    return a + b;
}

// 3. Nhan mo-dun nhi phan (Binary Add-and-Shift, trang 38 giao trinh)
uint512_t mul_mod(const uint512_t &x, const uint512_t &y, const uint512_t &p)
{
    uint512_t res; // Khoi tao = 0
    uint512_t a = mod_u512(x, p);
    uint512_t b = mod_u512(y, p);

    for (int i = 0; i < 512; i++)
    {
        if (get_bit(b, i) == 1)
            res = add_mod(res, a, p);
        a = add_mod(a, a, p); // Nhan doi a (mod p)
    }
    return res;
}

// 4. Luy thua mo-dun (Square-and-Multiply, trang 38 giao trinh)
uint512_t modular_exponentiation(const uint512_t &base, const uint512_t &exp, const uint512_t &mod)
{
    uint512_t res;
    res.digits[0] = 1; // Khoi tao = 1
    res = mod_u512(res, mod);
    uint512_t b = mod_u512(base, mod);

    for (int i = 0; i < 512; i++)
    {
        if (get_bit(exp, i) == 1)
            res = mul_mod(res, b, mod);
        b = mul_mod(b, b, mod); // Binh phuong b (mod p)
    }
    return res;
}

// Ham phu: sinh so ngau nhien co do dai dung bitsize bit (va ep thanh so le neu odd = true)
static uint512_t random_u512_bits(prng_ctx *ctx, size_t bitsize, bool force_odd)
{
    uint512_t res;
    for (size_t i = 0; i < 8; i++)
        res.digits[i] = prng_next_u64(ctx);

    // Xoa cac bit cao vuot qua bitsize
    for (int i = 511; i >= (int)bitsize; i--)
        res.digits[i / 64] &= ~(1ULL << (i % 64));

    if (bitsize > 0)
        set_bit(res, (int)bitsize - 1); // Bat bit cao nhat de du do dai bit
    if (force_odd)
        set_bit(res, 0); // Bat bit 0 de thanh so le
    return res;
}

// Ham phu: tinh nhanh (a % s) voi s nho (dung de sang so nguyen to nho)
static uint64_t mod_small(const uint512_t &a, uint64_t s)
{
    uint64_t rem = 0;
    for (int i = 7; i >= 0; i--)
        rem = (uint64_t)((((uint128_t)rem << 64) | a.digits[i]) % s);
    return rem;
}

// 5. Kiem tra nguyen to Miller-Rabin (k = 40 -> sai so < 2^-80)
bool is_prime_miller_rabin(prng_ctx *ctx, const uint512_t &n, int k)
{
    uint512_t two, three, one;
    one.digits[0] = 1;
    two.digits[0] = 2;
    three.digits[0] = 3;

    if (n < two)
        return false;
    if (n == two || n == three)
        return true;
    if (!is_odd(n))
        return false;

    // Phan ra n - 1 = 2^r * m (m le)
    uint512_t n_minus_1 = n - one;
    uint512_t m = n_minus_1;
    int r = 0;
    while (!is_odd(m))
    {
        m = m >> 1;
        r++;
    }

    // Khoi tao gioi han sinh co so ngau nhien a trong [2, n - 2]
    uint512_t range = n - three; // n - 3

    for (int round = 0; round < k; round++)
    {
        uint512_t rand_val = random_u512_bits(ctx, 512, false);
        uint512_t a = mod_u512(rand_val, range) + two;

        uint512_t x = modular_exponentiation(a, m, n);
        if (x == one || x == n_minus_1)
            continue;

        bool passed = false;
        for (int j = 0; j < r - 1; j++)
        {
            x = mul_mod(x, x, n);
            if (x == n_minus_1)
            {
                passed = true;
                break;
            }
            if (x == one)
                return false; // Chac chan la hop so
        }
        if (!passed)
            return false; // Chac chan la hop so
    }
    return true;
}

// 6. Sinh Safe Prime p = 2q + 1 (p va q deu la so nguyen to)
uint512_t generate_safe_prime(prng_ctx *ctx, size_t bitsize)
{
    // Bang 50 so nguyen to nho dau tien (bo qua 2) de loc nhanh ~90% hop so
    static const uint64_t small_primes[] = {3,   5,   7,   11,  13,  17,  19,  23,  29,  31,  37,  41,  43,
                                            47,  53,  59,  61,  67,  71,  73,  79,  83,  89,  97,  101, 103,
                                            107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173,
                                            179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233};
    const size_t num_small = sizeof(small_primes) / sizeof(small_primes[0]);

    uint512_t one;
    one.digits[0] = 1;

    while (true)
    {
        // Sinh ung vien le q co (bitsize - 1) bit
        uint512_t q = random_u512_bits(ctx, bitsize - 1, true);

        // Bo loc nhanh: kiem tra ca q va p = 2q + 1 co chia het cho so nho khong
        bool composite = false;
        for (size_t i = 0; i < num_small; i++)
        {
            uint64_t sp = small_primes[i];
            uint64_t rem_q = mod_small(q, sp);
            if (rem_q == 0 || (2 * rem_q + 1) % sp == 0)
            {
                composite = true;
                break;
            }
        }
        if (composite)
            continue;

        // Vuot qua bo loc moi goi Miller-Rabin cho q, roi den p = 2q + 1
        if (!is_prime_miller_rabin(ctx, q, 40))
            continue;

        uint512_t p = (q << 1) + one;
        if (is_prime_miller_rabin(ctx, p, 40))
            return p;
    }
}

// 7. Sinh khoa rieng ngau nhien a trong [2, p - 2]
uint512_t generate_private_key(prng_ctx *ctx, const uint512_t &p)
{
    uint512_t two, three;
    two.digits[0] = 2;
    three.digits[0] = 3;
    uint512_t range = p - three;
    uint512_t rand_val = random_u512_bits(ctx, 512, false);
    return mod_u512(rand_val, range) + two;
}