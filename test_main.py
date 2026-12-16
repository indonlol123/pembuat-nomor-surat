import unittest
from main import nomor_surat
class T(unittest.TestCase):
    def test_nomor(self): self.assertEqual(nomor_surat(7,"adm",12,2026),"007/ADM/XII/2026")
if __name__=="__main__": unittest.main()
