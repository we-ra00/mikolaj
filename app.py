import random
import time
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

st.set_page_config(page_title="Projekt Mikołaj", layout="centered")
st.title("Projekt Mikołaj — animacja")


def rysuj_kolo(ax, x, y, promien, kolor, zorder=3):
    kolo = patches.Circle((x, y), promien, color=kolor, zorder=zorder)
    ax.add_patch(kolo)


def rysuj_wielokat(ax, punkty, kolor, zorder=3):
    wielokat = patches.Polygon(punkty, closed=True, color=kolor, zorder=zorder)
    ax.add_patch(wielokat)


def rysuj_elipse(ax, x, y, szerokosc, wysokosc, kat, kolor, zorder=3):
    elipsa = patches.Ellipse(
        (x, y), szerokosc, wysokosc, angle=kat, color=kolor, zorder=zorder
    )
    ax.add_patch(elipsa)


def rysuj_choinke(ax, cx, base_y, wysokosc, szerokosc, kolor="#1b4332", zorder=2):
    # Pień
    pien_w = szerokosc * 0.16
    pien_h = wysokosc * 0.14
    pien = patches.Rectangle(
        (cx - pien_w / 2, base_y - pien_h), pien_w, pien_h, color="#5c4033", zorder=zorder
    )
    ax.add_patch(pien)

    # Trzy warstwy gałęzi
    for idx, (scale_w, offset_y, h_part) in enumerate([
        (1.0, 0.0, wysokosc * 0.42),
        (0.78, wysokosc * 0.26, wysokosc * 0.38),
        (0.55, wysokosc * 0.50, wysokosc * 0.34),
    ]):
        w = szerokosc * scale_w
        y0 = base_y + offset_y
        punkty = np.array([
            [cx - w / 2, y0],
            [cx + w / 2, y0],
            [cx, y0 + h_part],
        ])
        rysuj_wielokat(ax, punkty, kolor, zorder=zorder + idx * 0.01)


def rysuj_duza_choinke_z_ozdobami(ax, cx, base_y):
    rysuj_choinke(ax, cx, base_y, wysokosc=6.2, szerokosc=3.6, kolor="#2d6a4f", zorder=2)

    # Bombki
    bombki = [
        (cx - 0.8, base_y + 0.8, "#ff595e"),
        (cx + 0.7, base_y + 1.0, "#ffca3a"),
        (cx + 0.1, base_y + 1.7, "#1982c4"),
        (cx - 0.6, base_y + 2.4, "#ffca3a"),
        (cx + 0.5, base_y + 2.6, "#ff595e"),
        (cx - 0.2, base_y + 3.4, "#ffca3a"),
        (cx + 0.3, base_y + 4.1, "#ff595e"),
    ]
    for bx, by, bkol in bombki:
        rysuj_kolo(ax, bx, by, promien=0.18, kolor=bkol, zorder=2.5)

    # Gwiazda na czubku
    czubek_y = base_y + 5.15
    rysuj_elipse(ax, cx, czubek_y, 0.75, 0.25, 0, "#ffd166", zorder=2.6)
    rysuj_elipse(ax, cx, czubek_y, 0.25, 0.75, 0, "#ffd166", zorder=2.6)
    rysuj_kolo(ax, cx, czubek_y, promien=0.22, kolor="#fff3b0", zorder=2.7)


def rysuj_las_w_tle(ax):
    # Zaspa śnieżna na dole
    snieg_ziemia = patches.Rectangle((-10, -10), 20, 3.2, color="#e9ecef", zorder=1.2)
    ax.add_patch(snieg_ziemia)

    # Rząd choinek w tle
    drzewa = [
        (-8.5, -6.8, 4.8, 2.5, "#143628"),
        (-6.2, -6.8, 5.6, 2.8, "#1b4332"),
        (-0.3, -6.8, 4.5, 2.4, "#143628"),
        (1.6, -6.8, 5.2, 2.6, "#1b4332"),
        (8.4, -6.8, 5.0, 2.5, "#143628"),
    ]
    for dx, dy, dh, dw, dkol in drzewa:
        rysuj_choinke(ax, dx, dy, wysokosc=dh, szerokosc=dw, kolor=dkol, zorder=1.5)


def rysuj_kominek(ax, kx, ky, migotanie=1.0):
    # Podłoga / dywanik przed kominkiem
    dywan = patches.Ellipse((kx + 0.5, ky - 0.1), 5.2, 1.1, angle=0, color="#6a040f", zorder=1.3)
    ax.add_patch(dywan)

    # Obudowa kominka (ceglana)
    obudowa = patches.Rectangle((kx - 1.6, ky), 3.6, 4.6, color="#8d3b2b", zorder=1.6)
    ax.add_patch(obudowa)

    # Gzyms kominka
    gzyms = patches.Rectangle((kx - 1.9, ky + 4.5), 4.2, 0.55, color="#5c261c", zorder=1.7)
    ax.add_patch(gzyms)

    # Palenisko
    palenisko = patches.Rectangle((kx - 1.0, ky), 2.4, 2.6, color="#1a1a1d", zorder=1.8)
    ax.add_patch(palenisko)

    # Polana drewna
    rysuj_elipse(ax, kx - 0.2, ky + 0.35, 1.2, 0.32, 8, "#4a2c18", zorder=1.9)
    rysuj_elipse(ax, kx + 0.5, ky + 0.35, 1.2, 0.32, -8, "#3b2212", zorder=1.9)

    # Płomienie ognia
    h_ogien = 1.35 * migotanie
    rysuj_wielokat(
        ax,
        [[kx - 0.7, ky + 0.45], [kx + 0.9, ky + 0.45], [kx + 0.1, ky + 0.45 + h_ogien]],
        "#ff5400",
        zorder=2.0,
    )
    rysuj_wielokat(
        ax,
        [[kx - 0.4, ky + 0.45], [kx + 0.6, ky + 0.45], [kx + 0.1, ky + 0.45 + h_ogien * 0.72]],
        "#ffbd00",
        zorder=2.1,
    )
    rysuj_kolo(ax, kx + 0.1, ky + 0.85, promien=0.25 * migotanie, kolor="#fff3b0", zorder=2.2)


liczba_platkow = 140

if "nr_zyczen" not in st.session_state:
    st.session_state.nr_zyczen = 0
if "x_snieg" not in st.session_state:
    st.session_state.x_snieg = np.random.uniform(-10, 10, liczba_platkow)
if "y_snieg" not in st.session_state:
    st.session_state.y_snieg = np.random.uniform(-10, 10, liczba_platkow)
if "rozmiary" not in st.session_state:
    st.session_state.rozmiary = np.random.uniform(12, 42, liczba_platkow)
if "predkosc_baza" not in st.session_state:
    st.session_state.predkosc_baza = np.random.uniform(0.35, 0.75, liczba_platkow)
if "krok" not in st.session_state:
    st.session_state.krok = 0

lista_zyczen = [
    "Wesołych Świąt od Mikołaja i Rudolfa!",
    "Śnieżnych, spokojnych i radosnych Świąt!",
    "Szczęśliwego Nowego Roku i mnóstwa prezentów!",
]

scena_tla = st.radio(
    "Wybierz scenerię w tle:",
    ["Nocny las i choinka", "Kominek i choinka"],
    horizontal=True,
)

col1, col2, col3 = st.columns(3)
with col1:
    animuj = st.checkbox("Animuj śnieg", value=True)
with col2:
    zamiec = st.checkbox("Zamieć śnieżna", value=False)
with col3:
    if st.button("Resetuj śnieg"):
        st.session_state.x_snieg = np.random.uniform(-10, 10, liczba_platkow)
        st.session_state.y_snieg = np.random.uniform(-10, 10, liczba_platkow)

if st.button("Zmień życzenia"):
    st.session_state.nr_zyczen = (st.session_state.nr_zyczen + 1) % len(lista_zyczen)

predkosc_mnoznik = st.slider("Prędkość opadania śniegu", 0.5, 3.0, 1.0, 0.25)
mnoznik_aktywny = (2.8 if zamiec else 1.0) * predkosc_mnoznik


def przesun_snieg(mnoznik):
    st.session_state.krok += 1
    st.session_state.y_snieg = (
        st.session_state.y_snieg - st.session_state.predkosc_baza * mnoznik
    )
    if zamiec:
        st.session_state.x_snieg = st.session_state.x_snieg - 0.12 * mnoznik

    for i in range(liczba_platkow):
        if st.session_state.y_snieg[i] < -10:
            st.session_state.y_snieg[i] = random.uniform(9.5, 10.5)
            st.session_state.x_snieg[i] = random.uniform(-10, 12)
        if st.session_state.x_snieg[i] < -10:
            st.session_state.x_snieg[i] = 10.0


def zbuduj_scene(x_sn, y_sn, tekst_zyczen, tryb_tla, krok):
    fig, ax = plt.subplots(figsize=(8, 8))
    kolor_tla = "#0b132b" if tryb_tla == "Nocny las i choinka" else "#231412"
    fig.patch.set_facecolor(kolor_tla)
    ax.set_facecolor(kolor_tla)

    if tryb_tla == "Nocny las i choinka":
        rysuj_las_w_tle(ax)
        rysuj_duza_choinke_z_ozdobami(ax, cx=6.8, base_y=-6.2)
    else:
        # Podłoga pokoju
        podloga = patches.Rectangle((-10, -10), 20, 3.3, color="#3d261c", zorder=1.2)
        ax.add_patch(podloga)
        rysuj_kominek(ax, kx=6.8, ky=-6.7, migotanie=0.92 + 0.15 * np.sin(krok * 0.7))
        rysuj_duza_choinke_z_ozdobami(ax, cx=-6.8, base_y=-6.2)

    ax.scatter(
        x_sn,
        y_sn,
        color="white",
        s=st.session_state.rozmiary,
        alpha=0.8,
        edgecolors="none",
        zorder=1.7,
    )

    # --- RYSOWANIE ŚWIĘTEGO MIKOŁAJA ---
    x_m = -2.2
    y_m = 0.0

    rysuj_elipse(ax, x_m - 0.8, y_m - 6.5, 1.2, 0.6, 0, "black", zorder=3)
    rysuj_elipse(ax, x_m + 0.8, y_m - 6.5, 1.2, 0.6, 0, "black", zorder=3)
    rysuj_wielokat(
        ax,
        [[x_m - 1.2, y_m - 6.2], [x_m - 0.4, y_m - 6.2], [x_m - 0.4, y_m - 5.5], [x_m - 1.2, y_m - 5.5]],
        "#d90429",
    )
    rysuj_wielokat(
        ax,
        [[x_m + 0.4, y_m - 6.2], [x_m + 1.2, y_m - 6.2], [x_m + 1.2, y_m - 5.5], [x_m + 0.4, y_m - 5.5]],
        "#d90429",
    )

    rysuj_kolo(ax, x_m, y_m - 3.5, promien=2.5, kolor="#d90429")

    pas = patches.Rectangle((x_m - 2.4, y_m - 4.0), 4.8, 0.7, color="black", zorder=4)
    ax.add_patch(pas)
    klamra = patches.Rectangle(
        (x_m - 0.5, y_m - 4.1),
        1.0,
        0.9,
        edgecolor="#ffd700",
        facecolor="none",
        linewidth=3,
        zorder=5,
    )
    ax.add_patch(klamra)

    rysuj_elipse(ax, x_m - 2.3, y_m - 2.8, 1.6, 0.8, 140, "#d90429", zorder=3)
    rysuj_elipse(ax, x_m + 2.3, y_m - 2.8, 1.6, 0.8, 40, "#d90429", zorder=3)
    rysuj_kolo(ax, x_m - 2.9, y_m - 2.3, 0.4, "white", zorder=4)
    rysuj_kolo(ax, x_m + 2.9, y_m - 2.3, 0.4, "white", zorder=4)
    rysuj_kolo(ax, x_m - 3.1, y_m - 2.1, 0.35, "#8b5a2b", zorder=3)
    rysuj_kolo(ax, x_m + 3.1, y_m - 2.1, 0.35, "#8b5a2b", zorder=3)

    rysuj_kolo(ax, x_m - 2.5, y_m - 4.5, promien=1.5, kolor="#8b5a2b", zorder=4)
    rysuj_kolo(ax, x_m - 2.2, y_m - 3.5, promien=0.5, kolor="#8b5a2b", zorder=4)
    rysuj_kolo(ax, x_m - 2.2, y_m - 3.5, promien=0.15, kolor="#ffd700", zorder=5)

    punkty_brody = np.array([
        [x_m - 1.5, y_m - 0.2],
        [x_m + 1.5, y_m - 0.2],
        [x_m, y_m - 2.4],
    ])
    rysuj_wielokat(ax, punkty_brody, kolor="#f8f9fa")
    for offset in [-1.2, -0.6, 0.0, 0.6, 1.2]:
        rysuj_kolo(ax, x_m + offset, y_m - 0.4, promien=0.5, kolor="#f8f9fa")

    rysuj_kolo(ax, x_m, y_m, promien=1.2, kolor="#ffdbac")
    rysuj_kolo(ax, x_m - 0.4, y_m + 0.1, promien=0.12, kolor="black")
    rysuj_kolo(ax, x_m + 0.4, y_m + 0.1, promien=0.12, kolor="black")
    rysuj_kolo(ax, x_m - 0.6, y_m - 0.2, promien=0.2, kolor="#ffadad")
    rysuj_kolo(ax, x_m + 0.6, y_m - 0.2, promien=0.2, kolor="#ffadad")
    rysuj_kolo(ax, x_m, y_m - 0.1, promien=0.2, kolor="#e63946")

    punkty_czapki = np.array([
        [x_m - 1.1, y_m + 0.9],
        [x_m + 1.1, y_m + 0.9],
        [x_m, y_m + 2.8],
    ])
    rysuj_wielokat(ax, punkty_czapki, kolor="#d90429")
    otok_czapki = patches.Rectangle(
        (x_m - 1.2, y_m + 0.6), 2.4, 0.4, color="#f8f9fa", zorder=4
    )
    ax.add_patch(otok_czapki)
    rysuj_kolo(ax, x_m, y_m + 2.8, promien=0.3, kolor="#f8f9fa")

    # --- RYSOWANIE RENIFERA ---
    x_r = 2.6
    y_r = -1.5

    rysuj_wielokat(
        ax,
        [[x_r - 1.0, y_r - 4.5], [x_r - 0.6, y_r - 4.5], [x_r - 0.6, y_r - 3.0], [x_r - 1.0, y_r - 3.0]],
        "#6f4e37",
    )
    rysuj_wielokat(
        ax,
        [[x_r + 0.6, y_r - 4.5], [x_r + 1.0, y_r - 4.5], [x_r + 1.0, y_r - 3.0], [x_r + 0.6, y_r - 3.0]],
        "#6f4e37",
    )
    rysuj_elipse(ax, x_r - 0.8, y_r - 4.6, 0.5, 0.3, 0, "black")
    rysuj_elipse(ax, x_r + 0.8, y_r - 4.6, 0.5, 0.3, 0, "black")

    rysuj_elipse(ax, x_r, y_r - 2.5, 2.6, 1.8, 0, "#8b5a2b")
    rysuj_elipse(ax, x_r - 0.6, y_r - 1.2, 0.8, 1.6, 20, "#8b5a2b")
    rysuj_kolo(ax, x_r - 0.9, y_r - 0.3, promien=0.8, kolor="#8b5a2b")
    rysuj_elipse(ax, x_r - 1.4, y_r - 0.5, 1.0, 0.7, -10, "#8b5a2b")
    rysuj_elipse(ax, x_r - 0.4, y_r + 0.3, 0.3, 0.8, 45, "#8b5a2b")

    punkty_rog_lewy = np.array([
        [x_r - 0.9, y_r + 0.5],
        [x_r - 1.3, y_r + 1.5],
        [x_r - 0.8, y_r + 1.2],
    ])
    punkty_rog_prawy = np.array([
        [x_r - 0.7, y_r + 0.5],
        [x_r - 0.3, y_r + 1.5],
        [x_r - 0.6, y_r + 1.1],
    ])
    rysuj_wielokat(ax, punkty_rog_lewy, "#5c4033")
    rysuj_wielokat(ax, punkty_rog_prawy, "#5c4033")

    rysuj_kolo(ax, x_r - 1.1, y_r - 0.1, promien=0.08, kolor="black")
    rysuj_kolo(ax, x_r - 1.8, y_r - 0.5, promien=0.22, kolor="#e63946")
    rysuj_elipse(ax, x_r + 1.2, y_r - 2.1, 0.4, 0.8, -30, "#8b5a2b")

    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    ax.axis("off")

    fig.text(
        0.5,
        0.93,
        tekst_zyczen,
        ha="center",
        va="center",
        color="#ffffff",
        fontsize=15,
        fontweight="bold",
    )
    fig.subplots_adjust(left=0.02, right=0.98, top=0.86, bottom=0.02)
    return fig


aktualne_zyczenia = lista_zyczen[st.session_state.nr_zyczen]
fig = zbuduj_scene(
    st.session_state.x_snieg,
    st.session_state.y_snieg,
    aktualne_zyczenia,
    scena_tla,
    st.session_state.krok,
)
st.pyplot(fig, use_container_width=True)
plt.close(fig)

if animuj:
    przesun_snieg(mnoznik_aktywny)
    time.sleep(0.08)
    st.rerun()
