SBOX = [7,9,5,6,14,10,12,8,1,2,13,15,4,11,0,3]
INV_SBOX = [0]*16
for i,v in enumerate(SBOX):
    INV_SBOX[v] = i

PBOX = [1,4,5,6,3,7,2,0]  # forward bit permutation
INV_PBOX = [0]*8
for i, p in enumerate(PBOX):
    INV_PBOX[p] = i

def twist(n):
    return SBOX[n]

def twist_inv(n):
    return INV_SBOX[n]

def perm(bits):
    """apply PBOX to 8-bit value"""
    out = 0
    for i in range(8):
        if bits & (1 << i):
            out |= (1 << PBOX[i])
    return out

def perm_inv(bits):
    """apply inverse PBOX to 8-bit value"""
    out = 0
    for i in range(8):
        if bits & (1 << i):
            out |= (1 << INV_PBOX[i])
    return out

def round_keys(master_key=0xAB):
    return [(master_key + i) % 256 for i in range(9)]  # 8 rounds + final

def encrypt_byte(pt, master_key=0xAB):
    k = round_keys(master_key)
    x = pt & 0xFF
    for r in range(8):
        x ^= k[r]                   # add round key
        hi = twist((x >> 4) & 0xF)  # S-box high nibble
        lo = twist(x & 0xF)         # S-box low nibble
        x = ((hi << 4) | lo) & 0xFF
        x = perm(x)                 # P-box
    x ^= k[8]                        # final whitening
    return x

def decrypt_byte(ct, master_key=0xAB):
    k = round_keys(master_key)[::-1]  # reversed keys
    x = ct & 0xFF
    x ^= k[0]                          # undo whitening
    for r in range(8):
        x = perm_inv(x)                # inverse P-box
        hi = twist_inv((x >> 4) & 0xF) # inverse S-box
        lo = twist_inv(x & 0xF)
        x = ((hi << 4) | lo) & 0xFF
        x ^= k[r+1]                    # undo round key
    return x

# --- text helpers ---
def encrypt_text(s, master_key=0xAB):
    return [encrypt_byte(ord(c), master_key) for c in s]

def decrypt_bytes(byte_list, master_key=0xAB):
    return "".join(chr(decrypt_byte(b, master_key)) for b in byte_list)

# Interactive mode
if __name__ == "__main__":
    master_key = 0xAB  # Default key
    while True:
        mode = input("\nMode (e=encrypt, d=decrypt, q=quit): ").strip().lower()
        if mode == 'q':
            print("Goodbye!")
            break
        elif mode in ['e', 'd']:
            if mode == 'e':
                pt = input("Enter plaintext: ").strip()
                if not pt:
                    print("Empty input!")
                    continue
                ct = encrypt_text(pt, master_key)
                print(f"Plain:  '{pt}'")
                print(f"Cipher: '{' '.join(f'{b:02X}' for b in ct)}' ({' '.join(f'0x{b:02X}' for b in ct)})")
            else:  # decrypt
                ct_hex = input("Enter ciphertext (hex bytes separated by space, e.g. C7 A2): ").strip()
                try:
                    ct_bytes = [int(h, 16) for h in ct_hex.split()]
                    dec = decrypt_bytes(ct_bytes, master_key)
                    print(f"Cipher:  {' '.join(f'0x{b:02X}' for b in ct_bytes)}")
                    print(f"Plain:  '{dec}'")
                except ValueError:
                    print("Invalid hex input!")
        else:
            print("Invalid mode! Use e, d, or q.")
