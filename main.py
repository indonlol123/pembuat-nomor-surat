"""CLI Python pembuat nomor surat resmi berurutan dengan kode unit, bulan Romawi, dan tahun."""
import argparse
ROMAWI=["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
def nomor_surat(urut,kode,bulan,tahun):
    if not 1<=bulan<=12: raise ValueError("bulan 1-12")
    return f"{urut:03d}/{kode.upper()}/{ROMAWI[bulan-1]}/{tahun}"
def main():
    p=argparse.ArgumentParser(description="Buat nomor surat"); p.add_argument("urut",type=int); p.add_argument("kode"); p.add_argument("bulan",type=int); p.add_argument("tahun",type=int); a=p.parse_args()
    print(nomor_surat(a.urut,a.kode,a.bulan,a.tahun))
if __name__=="__main__": main()
