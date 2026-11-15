#ifndef DH_H
#define DH_H

#include "prng.h"
#include "u512.h"
#include <stdint.h>

uint512_t mod_u512(const uint512_t &x, const uint512_t &p);                    // Chia lay du nhi phan
uint512_t add_mod(const uint512_t &x, const uint512_t &y, const uint512_t &p); // cong mo-dun
uint512_t mul_mod(const uint512_t &x, const uint512_t &y, const uint512_t &p); // nhan mo-dun

uint512_t modular_exponentiation(const uint512_t &base, const uint512_t &exp, const uint512_t &mod); // luy thua mo-dun
bool is_prime_miller_rabin(prng_ctx *ctx, const uint512_t &n, int k = 40); // ham kiem tra nguyen to Miller-Rabin
uint512_t generate_safe_prime(prng_ctx *ctx, size_t bitsize = 512);
uint512_t generate_private_key(prng_ctx *ctx, const uint512_t &p);

#endif
