#include "u512.h"

// 1. So sanh bang: tat ca 8 toa deu phai giong nhau
bool operator==(const uint512_t &a, const uint512_t &b)
{
    for (size_t i = 0; i < 8; i++)
    {
        if (a.digits[i] != b.digits[i])
            return false;
    }
    return true;
}

// 2. So sanh nho hon: duyet tu toa cao nhat (7) xuong toa thap nhat (0)
bool operator<(const uint512_t &a, const uint512_t &b)
{
    for (int i = 7; i >= 0; i--)
    {
        if (a.digits[i] != b.digits[i])
            return a.digits[i] < b.digits[i];
    }
    return false;
}

bool operator>(const uint512_t &a, const uint512_t &b)
{
    return b < a;
}
bool operator<=(const uint512_t &a, const uint512_t &b)
{
    return !(b < a);
}
bool operator>=(const uint512_t &a, const uint512_t &b)
{
    return !(a < b);
}

// 3. Phep cong co nho: dung uint128_t de khong sot bit carry
uint512_t operator+(const uint512_t &a, const uint512_t &b)
{
    uint512_t res;
    uint64_t carry = 0;
    for (size_t i = 0; i < 8; i++)
    {
        uint128_t sum = (uint128_t)a.digits[i] + b.digits[i] + carry;
        res.digits[i] = (uint64_t)sum;
        carry = (uint64_t)(sum >> 64); // bit thu 64 day sang toa ke tiep
    }
    return res;
}

// 4. Phep tru co muon: luon dam bao a >= b
uint512_t operator-(const uint512_t &a, const uint512_t &b)
{
    uint512_t res;
    if (a < b)
        return res; // Tra ve 0 de chong underflow voi so khong dau
    uint64_t borrow = 0;
    for (size_t i = 0; i < 8; i++)
    {
        uint128_t sub = (uint128_t)b.digits[i] + borrow;
        if (a.digits[i] < sub)
        {
            // Thieu -> muon 2^64 tu toa (i + 1)
            res.digits[i] = (uint64_t)(((uint128_t)1 << 64) + a.digits[i] - sub);
            borrow = 1;
        }
        else
        {
            // Du -> tru thang
            res.digits[i] = (uint64_t)(a.digits[i] - sub);
            borrow = 0;
        }
    }
    return res;
}

// Kiem tra so 0
bool is_zero(const uint512_t &a)
{
    for (size_t i = 0; i < 8; i++)
    {
        if (a.digits[i] != 0)
            return false;
    }
    return true;
}

// Kiem tra so le: chi can nhin bit 0 cua toa 0
bool is_odd(const uint512_t &a)
{
    return (a.digits[0] & 1ULL) == 1ULL;
}

// Doc bit thu i (0..511)
int get_bit(const uint512_t &a, int i)
{
    return (int)((a.digits[i / 64] >> (i % 64)) & 1ULL);
}

// Bat bit thu i (0..511) len 1
void set_bit(uint512_t &a, int i)
{
    a.digits[i / 64] |= (1ULL << (i % 64));
}

// Dich trai 1 bit (nhan 2) lap lai shift lan
uint512_t operator<<(const uint512_t &a, int shift)
{
    uint512_t res = a;
    for (int s = 0; s < shift; s++)
    {
        uint64_t carry_bit = 0;
        for (size_t i = 0; i < 8; i++)
        {
            uint64_t next_carry = (res.digits[i] >> 63) & 1ULL; // lay bit 63 sap tran
            res.digits[i] = (res.digits[i] << 1) | carry_bit;
            carry_bit = next_carry;
        }
    }
    return res;
}

// Dich phai 1 bit (chia 2) lap lai shift lan
uint512_t operator>>(const uint512_t &a, int shift)
{
    uint512_t res = a;
    for (int s = 0; s < shift; s++)
    {
        uint64_t carry_bit = 0;
        for (int i = 7; i >= 0; i--)
        {
            uint64_t next_carry = res.digits[i] & 1ULL; // lay bit 0 sap roi ra
            res.digits[i] = (res.digits[i] >> 1) | (carry_bit << 63);
            carry_bit = next_carry;
        }
    }
    return res;
}

// In dang Hex chuan: du 16 ky tu moi toa (dem so 0 o dau)
void print_hex(const uint512_t &a)
{
    std::cout << "0x";
    for (int i = 7; i >= 0; i--)
    {
        std::cout << std::hex << std::setw(16) << std::setfill('0') << a.digits[i];
    }
    std::cout << std::dec << "\n";
}
