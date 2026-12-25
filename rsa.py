def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def extended_gcd(a, b):
    if b == 0:
        return (a, 1, 0)
    else:
        (g,x1,y1) = extended_gcd(b, a%b)
        return (g, y1, x1 - (a // b)*y1)

def mod_inverse(e, phi):
    (g,x,y) = extended_gcd(e, phi)
    if g!=1:
        raise ValueError("e and phi must be coprime")
    else:
        return x%phi

def mod_pow(base, exp, n):
    res = 1
    while exp > 0:
        if exp % 2 == 1:
            res = res*base % n
        base = base*base % n
        exp = exp // 2
    return res

def generate_keys(p, q, e = 17):
    n = p * q
    phi = (p-1)*(q-1)
    d = mod_inverse(e, phi)
    return (n, e), (n, d)

def encrypt(m, public_key):
    n, e = public_key            
    if m < 0 or m >= n:            
        raise ValueError("m must satisfy 0 <= m < n")
    return mod_pow(m, e, n)

def decrypt(c, private_key):
    n, d = private_key            
    if c < 0 or c >= n:            
        raise ValueError("c must satisfy 0 <= c < n")
    return mod_pow(c, d, n)

if __name__ == "__main__":
    print(gcd(48, 18))
    print(extended_gcd(48,18))
    print(mod_inverse(17, 3120))
    print(mod_pow(4, 13, 497))
    print(generate_keys(61, 53))
    public_key, private_key = generate_keys(61, 53)
    c = encrypt(65, public_key)
    print(c)                       
    print(decrypt(c, private_key))