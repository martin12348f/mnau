class Zamestnanec:
    
    def __init__(self, jmeno: str, prijmeni: str, vek: int, pozice: str, plat: float, oddeleni: str):
        self.jmeno = str(jmeno)
        self.prijmeni = str(prijmeni)
        self.vek = int(vek)
        self.pozice = str(pozice)
        self.plat = float(plat)
        self.oddeleni = str(oddeleni)

    def predstaveni(self):
        return f"{self.jmeno} {self.prijmeni}, {self.pozice} v oddělení {self.oddeleni}, věk: {self.vek}, plat: {self.plat} Kč"

zamestnanci = [
    Zamestnanec("Jan", "Novák", 30, "Programátor", 50000, "IT"),
    Zamestnanec("Petr", "Svoboda", 40, "Manažer", 70000, "Obchod"),
    Zamestnanec("Lucie", "Dvořáková", 28, "Analytik", 48000, "Finance"),
    Zamestnanec("Eva", "Procházková", 35, "Personalista", 45000, "HR"),
    Zamestnanec("Tomáš", "Horák", 50, "Ředitel", 90000, "Vedení"),
    Zamestnanec("Michaela", "Benešová", 27, "Tester", 42000, "IT"),
    Zamestnanec("Karel", "Král", 33, "Marketingový specialista", 46000, "Marketing"),
    Zamestnanec("Petra", "Veselá", 29, "Grafik", 44000, "Design"),
    Zamestnanec("Roman", "Kučera", 31, "Administrátor", 47000, "IT"),
    Zamestnanec("Hana", "Malá", 26, "Asistentka", 38000, "Podpora"),
]

for z in zamestnanci:
    print(z.predstaveni())
