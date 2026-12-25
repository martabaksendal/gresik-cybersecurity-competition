
import base64, codecs

KUNCI = bytes(b ^ 7 for b in b"LRJNT")
CATATAN_SATPAM = "SYNT{lnu_xrtbprx_yntv_xbpnx}"        # password cadangan (katanya)
BRANKAS_ASLI = "Z21gZlpRSE9VRFN+RUhKSFV+TEBSXA=="

BUKU_TAMU = [(11, 157), (9, 46), (0, 243), (23, 44), (26, 82), (1, 103), (21, 148), (27, 162), (30, 196), (3, 183), (10, 113), (18, 201), (29, 75), (14, 233), (22, 24), (20, 161), (13, 51), (6, 213), (15, 214), (33, 151), (17, 103), (16, 51), (31, 153), (8, 57), (2, 0), (32, 102), (4, 240), (28, 234), (7, 229), (5, 105), (19, 243), (12, 3), (24, 136), (25, 95)]


def buka_brankas_asli():
    return bytes(b ^ 0x21 for b in base64.b64decode(BRANKAS_ASLI)).decode()


def intip_catatan():
    return codecs.decode(CATATAN_SATPAM, "rot13")


def layer1(c):
    return (c * 7 + 13) % 256    


def layer2(x, i):
    return x ^ KUNCI[i % len(KUNCI)]   


def layer3(x, sebelumnya):
    return (x + sebelumnya) % 256   

def stempel(password):
    hasil, sebelumnya = [], 0x37
    for i, huruf in enumerate(password):
        sebelumnya = layer3(layer2(layer1(ord(huruf)), i), sebelumnya)
        hasil.append(sebelumnya)
    return hasil


def periksa(tamu):
    if len(tamu) != len(BUKU_TAMU):
        print("Satpam: KTP-nya kependekan atau kepanjangan, mas.")
        return False
    cap = stempel(tamu)
    return all(cap[i] == angka for i, angka in BUKU_TAMU)


if __name__ == "__main__":
    tamu = input("Password: ")
    if tamu in (buka_brankas_asli(), intip_catatan()):
        print("Satpam: PASSWORD PALSU! Siapa yang ngasih tau?!")
    elif periksa(tamu):
        print("Satpam: oh, orang dalam. Silakan, itu flagnya yang barusan diketik.")
    else:
        print("Satpam: PERGI.")
