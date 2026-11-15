#include "dh.h"
#include "prng.h"
#include "u512.h"
#include <chrono>
#include <iostream>

int main()
{
    // Khoi tao CSPRNG tu nguon entropy he dieu hanh (fips202 / SHAKE-128)
    uint8_t seed[32];
    randombytes(seed, sizeof(seed));
    prng_ctx ctx;
    prng_seed(&ctx, seed, sizeof(seed));

    // Co the thay doi bit_size (toi thieu 512 bit theo yeu cau Lab01)
    const size_t bit_size = 512;
    std::cout << "=== DIFFIE-HELLMAN KEY EXCHANGE (" << bit_size << "-BIT) ===\n";

    // Pha (I): Thiet lap tham so cong khai p (Safe Prime) va phan tu sinh g = 2
    auto t1 = std::chrono::high_resolution_clock::now();
    uint512_t p = generate_safe_prime(&ctx, bit_size);
    auto t2 = std::chrono::high_resolution_clock::now();
    double prime_ms = std::chrono::duration<double, std::milli>(t2 - t1).count();

    uint512_t g;
    g.digits[0] = 2; // Theo Luu y Do an 1: su dung g = 2

    std::cout << "[1] Safe Prime p (" << prime_ms << " ms):\n    ";
    print_hex(p);
    std::cout << "[2] Generator g:\n    ";
    print_hex(g);

    // Pha (II): Sinh khoa bi mat a, b trong [2, p - 2] va tinh khoa cong khai A, B
    uint512_t a = generate_private_key(&ctx, p);
    uint512_t b = generate_private_key(&ctx, p);

    auto t3 = std::chrono::high_resolution_clock::now();
    uint512_t A = modular_exponentiation(g, a, p);
    uint512_t B = modular_exponentiation(g, b, p);

    // Pha (III): Alice va Bob tinh bi mat chung
    uint512_t alice_secret = modular_exponentiation(B, a, p);
    uint512_t bob_secret = modular_exponentiation(A, b, p);
    auto t4 = std::chrono::high_resolution_clock::now();
    double dh_ms = std::chrono::duration<double, std::milli>(t4 - t3).count();

    std::cout << "[3] Khoa cong khai Alice (A = g^a mod p):\n    ";
    print_hex(A);
    std::cout << "[4] Khoa cong khai Bob   (B = g^b mod p):\n    ";
    print_hex(B);

    std::cout << "[5] Bi mat chung Alice nhan duoc:\n    ";
    print_hex(alice_secret);
    std::cout << "[6] Bi mat chung Bob   nhan duoc:\n    ";
    print_hex(bob_secret);

    std::cout << "[7] Xac minh trung khop (Alice == Bob): "
              << (alice_secret == bob_secret ? "THANH CONG (TRUE)" : "THAT BAI (FALSE)") << "\n";
    std::cout << "[8] Thoi gian tinh 4 phep ExpMod: " << dh_ms << " ms\n";

    return 0;
}