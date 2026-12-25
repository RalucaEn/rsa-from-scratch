# RSA from scratch

A small Python implementation of RSA, written to learn how the algorithm works.
It uses no external libraries.

## What it includes

- Euclidean and extended Euclidean algorithms
- Modular inverse
- Modular exponentiation by repeated squaring
- Key generation, encryption and decryption

## How to run

```
python rsa.py
```

## Example

With p = 61, q = 53 and e = 17:

- public key: (3233, 17)
- private key: (3233, 2753)
- encrypting 65 gives 2790
- decrypting 2790 gives 65

## Limitations

For learning only, not secure. The primes are small, there is no padding,
and the code does not check that p and q are prime.
