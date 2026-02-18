import pandas as pd

class KombinatorikaPack:
    def __init__(s, datapemain, infopack):
        """
        Inisialisasi dataset untuk analisis kombinatorika pack
        """
        s.df_players = pd.read_csv(datapemain)
        s.df_pack = pd.read_csv(infopack)

    def faktorial(s, n):
        """
        Implementasi faktorial manual menggunakan rekursi
        """
        if n <= 1:
            return 1
        else:
            return n * s.faktorial(n-1)

    def kombinasi_pack(s, total_pemain, ukuran_pack):
        pembilang = s.faktorial(total_pemain)
        penyebut = (
            s.faktorial(ukuran_pack) * 
            s.faktorial(total_pemain - ukuran_pack)
        )
        return pembilang // penyebut

    def permutasi_pack(s, total_pemain, ukuran_pack):
        pembilang = s.faktorial(total_pemain)
        penyebut = s.faktorial(total_pemain - ukuran_pack)
        return pembilang // penyebut

    def probabilitas(s, tier, rarity):
        pemain_sesuai_kriteria = s.df_players[
            (s.df_players['tier'] == tier) & 
            (s.df_players['rarity'] == rarity)
        ]
        total_pemain = len(s.df_players)
        total_pemain_filter = len(pemain_sesuai_kriteria)
        probabilitas = total_pemain_filter / total_pemain
        return {
            'tier': tier,
            'rarity': rarity,
            'total_pemain': total_pemain,
            'pemain_kategori': total_pemain_filter,
            'probabilitas(%)': probabilitas * 100
        }

    def probabilitas_bersyarat(s, tier_awal, tier_tujuan):
        pemain_asal = s.df_players[s.df_players['tier'] == tier_awal]
        pemain_tujuan = s.df_players[s.df_players['tier'] == tier_tujuan]
        total_pemain = len(s.df_players)
        total_pemain_asal = len(pemain_asal)
        total_pemain_tujuan = len(pemain_tujuan)
        return {
            'tier_awal': tier_awal,
            'tier_tujuan': tier_tujuan,
            'total_pemain_asal': total_pemain_asal,
            'total_pemain_tujuan': total_pemain_tujuan,
            'probabilitas(%)': (total_pemain_asal / total_pemain_tujuan) * 100
        }

def main():
    kombinatorika = KombinatorikaPack('datapemain.csv', 'infopack.csv')
    # kombinasi dan permutasi untuk setiap jenis pack
    # Premium Bronze Pack
    total_bronze = len(kombinatorika.df_players[kombinatorika.df_players['tier'] == 'Bronze'])
    ukuran_bronze = float(kombinatorika.df_pack[kombinatorika.df_pack['pack_type'] == 'Premium Bronze Pack']['players'].values[0])
    
    print(f"\nKombinasi dan Permutasi Premium Bronze Pack:")
    print(f"Total kombinasi yang mungkin: {kombinatorika.kombinasi_pack(total_bronze, int(ukuran_bronze))}")
    print(f"Total permutasi yang mungkin: {kombinatorika.permutasi_pack(total_bronze, int(ukuran_bronze))}")

    # Premium Silver Pack
    total_silver = len(kombinatorika.df_players[kombinatorika.df_players['tier'] == 'Silver'])
    ukuran_silver = float(kombinatorika.df_pack[kombinatorika.df_pack['pack_type'] == 'Premium Silver Pack']['players'].values[0])
    
    print(f"\nKombinasi dan Permutasi Premium Silver Pack:")
    print(f"Total kombinasi yang mungkin: {kombinatorika.kombinasi_pack(total_silver, int(ukuran_silver))}")
    print(f"Total permutasi yang mungkin: {kombinatorika.permutasi_pack(total_silver, int(ukuran_silver))}")

    # Premium Gold Pack
    total_gold = len(kombinatorika.df_players[kombinatorika.df_players['tier'] == 'Gold'])
    ukuran_gold = float(kombinatorika.df_pack[kombinatorika.df_pack['pack_type'] == 'Premium Gold Pack']['players'].values[0])
    
    print(f"\nKombinasi dan Permutasi Premium Gold Pack:")
    print(f"Total kombinasi yang mungkin: {kombinatorika.kombinasi_pack(total_gold, int(ukuran_gold))}")
    print(f"Total permutasi yang mungkin: {kombinatorika.permutasi_pack(total_gold, int(ukuran_gold))}")

    # probabilitas untuk setiap jenis pack
    pemain_types = [
        {'tier': 'Bronze', 'rarity': 'Rare'},
        {'tier': 'Bronze', 'rarity': 'Non-Rare'},
        {'tier': 'Silver', 'rarity': 'Rare'},
        {'tier': 'Silver', 'rarity': 'Non-Rare'},
        {'tier': 'Gold', 'rarity': 'Rare'},
        {'tier': 'Gold', 'rarity': 'Non-Rare'}
    ]

    for pack in pemain_types:
        print(f"\nProbabilitas Pack untuk mendapatkan pemain {pack['tier']} {pack['rarity']}:")
        prob = kombinatorika.probabilitas(
            pack['tier'], 
            pack['rarity']
        )
        print(prob)

    # probabilitas bersyarat untuk berbagai perpindahan tier
    print("\nProbabilitas Bersyarat:")
    prob = kombinatorika.probabilitas_bersyarat('Bronze', 'Silver')
    print(prob)
    prob = kombinatorika.probabilitas_bersyarat('Silver', 'Bronze')
    print(prob)
    prob = kombinatorika.probabilitas_bersyarat('Silver', 'Gold')
    print(prob)
    prob = kombinatorika.probabilitas_bersyarat('Gold', 'Silver')
    print(prob)
    prob = kombinatorika.probabilitas_bersyarat('Gold', 'Bronze')
    print(prob)
    prob = kombinatorika.probabilitas_bersyarat('Bronze', 'Gold')
    print(prob)

# run
main()
