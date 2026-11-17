#ifndef U512_H
#define U512_H

#define uint128_t __uint128_t
#include <iomanip>
#include <iostream>
#include <stddef.h>
#include <stdint.h>
#include <string.h>

using namespace std;

struct uint512_t
{
    uint64_t digits[8];

    // Constructor mặc định khởi tạo mảng toàn số 0
    uint512_t()
    {
        for (size_t i = 0; i < 8; i++)
        {
            digits[i] = 0;
        }
    }
};

uint512_t operator+(const uint512_t &a, const uint512_t &b);
uint512_t operator-(const uint512_t &a, const uint512_t &b);
bool operator==(const uint512_t &a, const uint512_t &b);
bool operator<(const uint512_t &a, const uint512_t &b);
bool operator>(const uint512_t &a, const uint512_t &b);
bool operator>=(const uint512_t &a, const uint512_t &b);
bool operator<=(const uint512_t &a, const uint512_t &b);

bool is_zero(const uint512_t &a);                    // kiem tra so 0
bool is_odd(const uint512_t &a);                     // kiem tra so le
int get_bit(const uint512_t &a, int i);              // doc bit thu i (0..511)
void set_bit(uint512_t &a, int i);                   // bat bit thu i (0..511)
uint512_t operator<<(const uint512_t &a, int shift); // dich trai 1 bit
uint512_t operator>>(const uint512_t &a, int shift); // dich phai 1 bit
void print_hex(const uint512_t &a);                  // in dang hex chuan

#endif