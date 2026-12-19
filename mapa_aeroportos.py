from pathlib import Path
import pandas as pd
import requests
import folium
from folium.features import DivIcon
from folium.plugins import Terminator
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.colors import LinearSegmentedColormap
import branca.colormap as cm

# 1. BASE DE DADOS (ICAO -> Nome de exibição)
aeroportos = {
    "SBBE": "Belém",
    "SBEG": "Manaus",
    "SBPV": "Porto Velho",
    "SBRB": "Rio Branco",
    "SBBV": "Boa Vista",
    "SBMQ": "Macapá",
    "SBPJ": "Palmas",
    "SBCZ": "Cruzeiro do Sul",
    "SBTF": "Tefé",
    "SBSN": "Santarém",
    "SBTT": "Tabatinga",
    "SBVH": "Vilhena",
    "SBMA": "Marabá",

    "SBSL": "São Luís",
    "SBTE": "Teresina",
    "SBFZ": "Fortaleza",
    "SBSG": "Natal",
    "SBJP": "João Pessoa",
    "SBRF": "Recife",
    "SBMO": "Maceió",
    "SBAR": "Aracaju",
    "SBSV": "Salvador",
    "SBIL": "Ilhéus",
    "SBPS": "Porto Seguro",
    "SBMS": "Mossoró",
    "SBPL": "Petrolina",
    "SBLE": "Lençóis",
    "SBIZ": "Imperatriz",
    "SBJU": "Juazeiro do Norte",
    "SBUF": "Paulo Afonso",
    "SBKG": "Campina Grande",
    "SBFN": "Fernando de Noronha",

    "SBBR": "Brasília",
    "SBGO": "Goiânia",
    "SBCY": "Cuiabá",
    "SBCG": "Campo Grande",
    "SBCR": "Corumbá",
    "SBAT": "Alta Floresta",
    "SBPP": "Ponta Porã",
    "SBBW": "Barra do Garças",

    "SBBH": "Belo Horizonte",
    "SBJF": "Juiz de Fora",
    "SBVT": "Vitória",
    "SBRJ": "Rio de Janeiro",
    "SBSP": "São Paulo",
    "SBKP": "Campinas",
    # "SBSJ": "São José dos Campos",
    "SBUL": "Uberlândia",
    "SBRP": "Ribeirão Preto",
    "SBMK": "Montes Claros",
    "SBIP": "Ipatinga",
    "SBUR": "Uberaba",
    # "SBAX": "Araxá",
    "SBDN": "Presidente Prudente",
    "SBSR": "São José do Rio Preto",
    "SBME": "Macaé",
    # "SBST": "Santos",
    "SBML": "Marília",

    "SBFI": "Foz do Iguaçu",
    "SBLO": "Londrina",
    "SBFL": "Florianópolis",
    "SBJV": "Joinville",
    "SBNF": "Navegantes",
    "SBPA": "Porto Alegre",
    "SBCX": "Caxias do Sul",
    "SBPK": "Pelotas",
    "SBMG": "Maringá",
    "SBCA": "Cascavel",
    "SBCH": "Chapecó",
    "SBPF": "Passo Fundo",
    "SBSM": "Santa Maria",
    "SBCT": "Curitiba",

    "SUMU": "Montevideo",
    "SABE": "Buenos Aires",
    "SCEL": "Santiago",
    "SGAS": "Asunción",
    "SLLP": "La Paz",
    "SPQU": "Arequipa",
    "SLVR": "Santa Cruz",
    "SLCB": "Cochabamba",
    "SCFA": "Antofagasta",
    "SACO": "Córdoba",
    "SASA": "Salta",
    "SAAR": "Rosário",
    "SCSE": "La Serena",
    "SPZO": "Cuzco",
    "SAME": "Mendoza",
    "SANT": "Tucumán",
    "SURV": "Rivera",
    "SULS": "Punta del Este",
    "SANE": "Santiago del Estero",
    "SATR": "Reconquista",
    "SARP": "Posadas",
    "SLAL": "Sucre",
    "SPJC": "Lima",
    "SAAV": "Santa Fé",
    "SAZM": "Mar del Plata",
    "SAZS": "Bariloche",
    "SEQM": "Quito",
    "SEGU": "Guayaquil",
    "SKBO": "Bogotá",
    "SVMI": "Caracas",
    "SAZN": "Neuquén",
    "SCIE": "Concepción",
    "SCTE": "Puerto Montt",
    "SAVC": "Com. Rivadavia",
    "SAWC": "El Calafate",
    "SCCI": "Punta Arenas",
    "SAWH": "Ushuaia",
    "EGYP": "Mount Pleasant",
    "SPHI": "Chiclayo",
    "SPQT": "Iquitos",
    "SKCL": "Cali",
    "SKRG": "Medellín",
    "SKBQ": "Barranquilla",
    "SYEC": "Georgetown",
    "SMJP": "Paramaribo",
    "SOCA": "Cayenne",

    "MPTO": "Cidade do Panamá",
    "MROC": "San José",
    "MNMG": "Manágua",
    "MSLP": "San Salvador",
    "MHTG": "Tegucigalpa",
    "MGGT": "Cidade da Guatemala",
    "MMUN": "Cancún",
    "MMMX": "Cidade do México",
    "MMGL": "Guadalajara",
    "MMMY": "Monterrey",
    "MMCU": "Chihuahua",
    "MUHA": "Havana",
    "MDSD": "Santo Domingo",
    "KMIA": "Miami",
    "KMSY": "Nova Orleans",
    "KIAH": "Houston",
    "KDFW": "Dallas",
    "KATL": "Atlanta",
    "KPHY": "Phoenix",
    "KLAX": "Los Angeles",
    "KSFO": "San Francisco",
    "KLAS": "Las Vegas",
    "KMCO": "Orlando",
    "KJFK": "Nova York",
    "KIAD": "Washington",
    "KORD": "Chicago",
    "KSTL": "St Louis",
    "KDEN": "Denver",
    "KSLC": "Salt Lake City",
    "KSEA": "Seattle",
    "CYYC": "Calgary",
    "CYWG": "Winnipeg",
    "KABQ": "Albuquerque",
    "KBOS": "Boston",
    "CYYZ": "Toronto",
    "CYVR": "Vancouver",
    "CYHZ": "Halifax",
    "PANC": "Anchorage",

    "FACT": "Cidade do Cabo",
    "FAOR": "Joanesburgo",
    "FNBJ": "Luanda",
    "HKJK": "Nairóbi",
    "HAAB": "Addis Ababa",
    "DNMM": "Lagos",
    "GOBD": "Dakar",
    "GMMN": "Casablanca",
    "HECA": "Cairo",
    "DAAG": "Algiers",
    "DTTA": "Tunis",
    "DGAA": "Acra",
    "GABS": "Bamako",
    "DIAP": "Abidjan",
    "FCBB": "Brazzaville",
    "DNAA": "Abuja",
    "HTDA": "Dar es Salaam",
    "FLKK": "Lusaka",
    "FMMI": "Antananarivo",
    "FYWH": "Windhoek",
    "FBSK": "Gaborone",
    "HUEN": "Kampala",
    "FEFF": "Bangui",
    "FKKD": "Douala",
    "FTTJ": "N'Djamena",
    "DNKN": "Kano",
    "DAAT": "Tamanrasset",
    "GVNP": "Praia",
    "FXMM": "Maseru",
    "GFLL": "Freetown",

    "LPPT": "Lisboa",
    "LEMD": "Madri",
    "LEBL": "Barcelona",
    "LFPG": "Paris",
    "EGLL": "Londres",
    "EIDW": "Dublin",
    "EGPH": "Edinburgo",
    "EBBR": "Bruxelas",
    "EHAM": "Amsterdam",
    "EDDF": "Frankfurt",
    "LSZH": "Zurique",
    "LOWW": "Viena",
    "EDDB": "Berlim",
    "EKCH": "Copenhagen",
    "EPWA": "Varsóvia",
    "LHBP": "Budapeste",
    "LIRF": "Roma",
    "LGAV": "Atenas",
    "LYBE": "Belgrado",
    "LBSF": "Sofia",
    "LROP": "Bucareste",
    "LTFM": "Istambul",
    "BIKF": "Reykjavik",
    "ENGM": "Oslo",
    "ESSA": "Estocolmo",
    "EFHK": "Helsinque",
    "ULLI": "São Petersburgo",
    "UUEE": "Moscou",
    "UMMS": "Minsk",
    "BGGH": "Nuuk",

    "OMDB": "Dubai",
    "OERK": "Riad",
    "ORBI": "Bagdá",
    "LLBG": "Tel Aviv",
    "UBBB": "Baku",
    "OIII": "Teerã",
    "OPKC": "Karachi",
    "OPLA": "Lahore",
    "UCFM": "Bishkek",
    "UACC": "Astana",
    "WIII": "Jacarta",
    "WSSS": "Singapura",
    "WMKK": "Kuala Lumpur",
    "VTBS": "Bangkok",
    "VGHS": "Dhaka",
    "VIDP": "Delhi",
    "VABB": "Mumbai",
    "VVTS": "Ho Chi Minh",
    "VVNB": "Hanói",
    "VHHH": "Hong Kong",
    "ZSPD": "Shanghai",
    "ZBAA": "Pequim",
    "RKSI": "Seul",
    "RJTT": "Tóquio",
    "RPLL": "Manila",
    "RCTP": "Taipei",
    "ZUCK": "Chongqing",
    "ZWWW": "Urumqi",
    "VOBL": "Bangalore",
    "UEEE": "Yakutsk",
    "ZMCK": "Ulan Bator",
    "URSS": "Sóchi",
    
    "YPPH": "Perth",
    "YPAD": "Adelaide",
    "YMML": "Melbourne",
    "YSSY": "Sydney",
    "YBBN": "Brisbane",
    "YBAS": "Alice Springs",
    "YPDN": "Darwin",
    "NZAA": "Auckland",
    "NZCH": "Christchurch",
    "NFFN": "Fiji",
    "AYPY": "Port Moresby"
}

# 1.1 DEFINIÇÃO DO COLORMAP CUSTOMIZADO (usado apenas para colorir os pontos)
cores_frio = [
    "#FFFFFF",  # Branco (Extremo -30)
    "#D3D3D3",  # Cinza claro
    "#FF00FF",  # Magenta/Rosa Choque
    "#4B0082",  # Indigo/Roxo
    "#000000",  # Preto (Ponto 0°C)
]
c1 = LinearSegmentedColormap.from_list("frio_wu", cores_frio)(np.linspace(0, 1, 150))
c2 = plt.cm.turbo(np.linspace(0, 1, 176))
c3 = plt.cm.pink(np.linspace(0, 1, 50))
col_combined_rgba = np.vstack((c1, c2, c3))

colors_hex = [mcolors.to_hex(c) for c in col_combined_rgba]
colormap_folium = cm.LinearColormap(
    colors=colors_hex,
    vmin=-30,
    vmax=45,
    caption="Temp (°C)",
)


def obter_timestamp_obs(obs):
    ts = obs.get("obsTime")
    if ts is not None:
        try:
            return pd.to_datetime(float(ts), unit="s", utc=True)
        except (ValueError, TypeError):
            pass
    for campo in ("reportTime", "receiptTime"):
        val = obs.get(campo)
        if val:
            parsed = pd.to_datetime(val, utc=True, errors="coerce")
            if pd.notna(parsed):
                return parsed
    return None


def main():
    # 2. COLETA DE DADOS DOS AEROPORTOS (METAR BATCH REQUEST)
    icaos = list(aeroportos.keys())
    url = f"https://aviationweather.gov/api/data/metar?ids={','.join(icaos)}&format=json"
    headers = {"User-Agent": "MapaAeroportosSite/1.0 (contato@exemplo.com)"}

    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()
    metars = resp.json()

    agora_utc = pd.Timestamp.now(tz="UTC")
    limite_segundos = 3600  # 1 hora

    obs_por_icao = {}
    for obs in metars:
        icao = obs.get("icaoId")
        if not icao or obs.get("temp") is None or obs.get("lat") is None or obs.get("lon") is None:
            continue

        obs_dt = obter_timestamp_obs(obs)
        if obs_dt is None:
            continue

        idade_seg = (agora_utc - obs_dt).total_seconds()
        if idade_seg < 0 or idade_seg >= limite_segundos:
            continue

        if icao not in obs_por_icao or obs_dt >= obs_por_icao[icao]["_dt"]:
            obs_copia = dict(obs)
            obs_copia["_dt"] = obs_dt
            obs_por_icao[icao] = obs_copia

    # 3. CRIAÇÃO DO MAPA
    m = folium.Map(
        location=[-16.0, -54.0],
        zoom_start=5,
        tiles=None,
    )

    folium.TileLayer(
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
        attr="Tiles © Esri",
        name="Esri Street",
        control=False,
    ).add_to(m)

    plotados = 0
    for icao, nome_cidade in aeroportos.items():
        obs = obs_por_icao.get(icao)
        if not obs:
            continue

        lat = float(obs["lat"])
        lon = float(obs["lon"])
        temp_real = float(obs["temp"])
        temp_round = int(round(temp_real))
        cor_ponto = colormap_folium(temp_real)

        texto_cor = (
            "white"
            if (temp_real >= 30 and temp_real < 40) or (temp_real <= 5 and temp_real > -15)
            else "black"
        )

        obs_hbr_str = obs["_dt"].tz_convert("America/Sao_Paulo").strftime("%H:%M")
        tooltip_txt = f"{nome_cidade} ({icao}): {temp_real:.1f} °C (METAR {obs_hbr_str})"

        folium.Marker(
            location=[lat, lon],
            tooltip=tooltip_txt,
            icon=DivIcon(
                icon_size=(26, 26),
                icon_anchor=(13, 13),
                html=f"""
                    <div style="
                        background-color: {cor_ponto};
                        border: 1px solid #333;
                        border-radius: 50%;
                        width: 24px;
                        height: 24px;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        color: {texto_cor};
                        font-size: 8pt;
                        font-family: sans-serif;
                        font-weight: bold;
                        ">
                        {temp_round}
                    </div>
                """,
            ),
        ).add_to(m)
        plotados += 1

    # --- ADIÇÃO 1: LINHA DIA/NOITE ---
    Terminator().add_to(m)

    # --- ADIÇÃO 2: CAIXINHA DE ATUALIZAÇÃO (HBR) ---
    horario_hbr = agora_utc.tz_convert("America/Sao_Paulo").strftime("%d/%m/%Y %H:%M HBR")

    folium.Marker(
        location=[-26.0, -35.0],
        icon=DivIcon(
            icon_size=(200, 36),
            icon_anchor=(100, 18),
            html=f"""
                <div style="
                    background-color: rgba(255, 255, 255, 0.85);
                    border: 2px solid black;
                    border-radius: 5px;
                    padding: 5px;
                    text-align: center;
                    font-family: sans-serif;
                    font-size: 10pt;
                    font-weight: bold;
                    color: black;
                    ">
                    Atualizado em:<br>{horario_hbr}
                </div>
            """,
        ),
    ).add_to(m)

    # Ajusta tamanho para ocupar bem a tela no site
    m.get_root().html.add_child(
        folium.Element("<style>html, body, #map { width: 100%; height: 100%; margin: 0; padding: 0; }</style>")
    )

    base_dir = Path(__file__).resolve().parent
    saida_html = base_dir / "mapa_aeroportos.html"
    m.save(str(saida_html))
    print(f"Mapa salvo em {saida_html} com {plotados} estações.")


if __name__ == "__main__":
    main()
