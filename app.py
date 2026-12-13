import random
import time
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

st.set_page_config(page_title="Projekt Mikołaj", layout="centered")
st.title("Projekt Mikołaj — animacja")


def rysuj_kolo(ax, x, y, promien, kolor, zorder=3):
    ax.add_patch(patches.Circle((x, y), promien, color=kolor, zorder=zorder))


def rysuj_wielokat(ax, punkty, kolor, zorder=3):
    ax.add_patch(patches.Polygon(punkty, closed=True, color=kolor, zorder=zorder))


def rysuj_elipse(ax, x, y, szerokosc, wysokosc, kat, kolor, zorder=3):
    ax.add_patch(
        patches.Ellipse((x, y), szerokosc, wysokosc, angle=kat, color=kolor, zorder=zorder)
    )


def rysuj_choinke(ax, cx, base_y, wysokosc, szerokosc, kolor="#1b4332", zorder=2):
    pien_w = szerokosc * 0.16
    pien_h = wysokosc * 0.14
    ax.add_patch(
        patches.Rectangle(
            (cx - pien_w / 2, base_y - pien_h), pien_w, pien_h, color="#5c4033", zorder=zorder
        )
    )
    for idx, (scale_w, offset_y, h_part) in enumerate([
        (1.0, 0.0, wysokosc * 0.42),
        (0.78, wysokosc * 0.26, wysokosc * 0.38),
        (0.55, wysokosc * 0.50, wysokosc * 0.34),
    ]):
        w = szerokosc * scale_w
        y0 = base_y + offset_y
        rysuj_wielokat(
            ax, np.array([[cx - w / 2, y0], [cx + w / 2, y0], [cx, y0 + h_part]]),
            kolor,
            zorder=zorder + idx * 0.01,
        )


def rysuj_duza_choinke_z_ozdobami(ax, cx, base_y):
    rysuj_choinke(ax, cx, base_y, wysokosc=6.2, szerokosc=3.6, kolor="#2d6a4f", zorder=2)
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

    czubek_y = base_y + 5.15
    rysuj_elipse(ax, cx, czubek_y, 0.75, 0.25, 0, "#ffd166", zorder=2.6)
    rysuj_elipse(ax, cx, czubek_y, 0.25, 0.75, 0, "#ffd166", zorder=2.6)
    rysuj_kolo(ax, cx, czubek_y, promien=0.22, kolor="#fff3b0", zorder=2.7)


def rysuj_las_w_tle(ax):
    ax.add_patch(patches.Rectangle((-10, -10), 20, 3.2, color="#e9ecef", zorder=1.2))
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
    ax.add_patch(patches.Ellipse((kx + 0.5, ky - 0.1), 5.2, 1.1, angle=0, color="#6a040f", zorder=1.3))
    ax.add_patch(patches.Rectangle((kx - 1.6, ky), 3.6, 4.6, color="#8d3b2b", zorder=1.6))
    ax.add_patch(patches.Rectangle((kx - 1.9, ky + 4.5), 4.2, 0.55, color="#5c261c", zorder=1.7))
    ax.add_patch(patches.Rectangle((kx - 1.0, ky), 2.4, 2.6, color="#1a1a1d", zorder=1.8))
    rysuj_elipse(ax, kx - 0.2, ky + 0.35, 1.2, 0.32, 8, "#4a2c18", zorder=1.9)
    rysuj_elipse(ax, kx + 0.5, ky + 0.35, 1.2, 0.32, -8, "#3b2212", zorder=1.9)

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


def rysuj_spadajaca_gwiazde(ax, gx, gy):
    # Warkocz (ślad w kierunku przeciwnym do lotu: w prawo i lekko w górę)
    ax.plot(
        [gx, gx + 1.2, gx + 2.4],
        [gy, gy + 0.45, gy + 0.9],
        color="#ffe066",
        linewidth=2.2,
        alpha=0.65,
        zorder=2.4,
    )
    ax.plot(
        [gx, gx + 0.7],
        [gy, gy + 0.26],
        color="#fff9db",
        linewidth=3.2,
        alpha=0.9,
        zorder=2.5,
    )
    # Jasna głowa gwiazdy
    rysuj_elipse(ax, gx, gy, 0.85, 0.24, -20, "#fff3b0", zorder=2.6)
    rysuj_elipse(ax, gx, gy, 0.24, 0.85, -20, "#fff3b0", zorder=2.6)
    rysuj_kolo(ax, gx, gy, promien=0.22, kolor="#ffffff", zorder=2.7)


liczba_platkow = 140

if "nr_zyczen" not in st.session_state:
    st.session_state.nr_zyczen = 0
if "krok" not in st.session_state:
    st.session_state.krok = 0
if "gwiazda_x" not in st.session_state:
    st.session_state.gwiazda_x = 6.5
if "gwiazda_y" not in st.session_state:
    st.session_state.gwiazda_y = 8.2
if (
    "x_snieg" not in st.session_state
    or "y_snieg" not in st.session_state
    or "rozmiary" not in st.session_state
    or "predkosc_baza" not in st.session_state
    or len(st.session_state.x_snieg) != liczba_platkow
):
    st.session_state.x_snieg = np.random.uniform(-10, 10, liczba_platkow)
    st.session_state.y_snieg = np.random.uniform(-10, 10, liczba_platkow)
    st.session_state.rozmiary = np.random.uniform(14, 46, liczba_platkow)
    st.session_state.predkosc_baza = np.random.uniform(0.7, 1.4, liczba_platkow)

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

col1, col2, col3, col4 = st.columns(4)
with col1:
    start_anim = st.button("Padający śnieg")
with col2:
    zamiec = st.checkbox("Zamieć", value=False)
with col3:
    if st.button("Resetuj śnieg"):
        st.session_state.x_snieg = np.random.uniform(-10, 10, liczba_platkow)
        st.session_state.y_snieg = np.random.uniform(-10, 10, liczba_platkow)
        st.session_state.gwiazda_x = 7.5
        st.session_state.gwiazda_y = 8.5
with col4:
    if st.button("Zmień życzenia"):
        st.session_state.nr_zyczen = (st.session_state.nr_zyczen + 1) % len(lista_zyczen)

predkosc_mnoznik = st.slider("Prędkość opadania śniegu", 0.5, 3.0, 1.2, 0.25)
mnoznik_aktywny = (2.6 if zamiec else 1.0) * predkosc_mnoznik


def przesun_snieg(mnoznik):
    st.session_state.krok += 1
    st.session_state.y_snieg = st.session_state.y_snieg - st.session_state.predkosc_baza * mnoznik
    if zamiec:
        st.session_state.x_snieg = st.session_state.x_snieg - 0.25 * mnoznik

    for i in range(liczba_platkow):
        if st.session_state.y_snieg[i] < -10:
            st.session_state.y_snieg[i] = random.uniform(9.5, 10.5)
            st.session_state.x_snieg[i] = random.uniform(-10, 12)
        if st.session_state.x_snieg[i] < -10:
            st.session_state.x_snieg[i] = 10.0

    # Ruch spadającej gwiazdy w lewo i lekko w dół
    st.session_state.gwiazda_x -= 0.75 * max(0.8, mnoznik * 0.7)
    st.session_state.gwiazda_y -= 0.28 * max(0.8, mnoznik * 0.7)
    if st.session_state.gwiazda_x < -9.5 or st.session_state.gwiazda_y < 2.5:
        st.session_state.gwiazda_x = random.uniform(5.5, 9.5)
        st.session_state.gwiazda_y = random.uniform(7.2, 9.2)


def zbuduj_scene(x_sn, y_sn, rozmiary_sn, tekst_zyczen, tryb_tla, krok, gx, gy):
    fig, ax = plt.subplots(figsize=(6.5, 6.5), dpi=90)
    kolor_tla = "#0b132b" if tryb_tla == "Nocny las i choinka" else "#231412"
    fig.patch.set_facecolor(kolor_tla)
    ax.set_facecolor(kolor_tla)

    if tryb_tla == "Nocny las i choinka":
        rysuj_las_w_tle(ax)
        rysuj_duza_choinke_z_ozdobami(ax, cx=6.8, base_y=-6.2)
    else:
        ax.add_patch(patches.Rectangle((-10, -10), 20, 3.3, color="#3d261c", zorder=1.2))
        rysuj_kominek(ax, kx=6.8, ky=-6.7, migotanie=0.92 + 0.15 * np.sin(krok * 0.7))
        rysuj_duza_choinke_z_ozdobami(ax, cx=-6.8, base_y=-6.2)

    rysuj_spadajaca_gwiazde(ax, gx, gy)

    ax.scatter(
        x_sn, y_sn, color="white", s=rozmiary_sn, alpha=0.85, edgecolors="none", zorder=1.7
    )

    # Mikołaj
    x_m, y_m = -2.2, 0.0
    rysuj_elipse(ax, x_m - 0.8, y_m - 6.5, 1.2, 0.6, 0, "black", zorder=3)
    rysuj_elipse(ax, x_m + 0.8, y_m - 6.5, 1.2, 0.6, 0, "black", zorder=3)
    rysuj_wielokat(ax, [[x_m - 1.2, y_m - 6.2], [x_m - 0.4, y_m - 6.2], [x_m - 0.4, y_m - 5.5], [x_m - 1.2, y_m - 5.5]], "#d90429")
    rysuj_wielokat(ax, [[x_m + 0.4, y_m - 6.2], [x_m + 1.2, y_m - 6.2], [x_m + 1.2, y_m - 5.5], [x_m + 0.4, y_m - 5.5]], "#d90429")
    rysuj_kolo(ax, x_m, y_m - 3.5, promien=2.5, kolor="#d90429")
    ax.add_patch(patches.Rectangle((x_m - 2.4, y_m - 4.0), 4.8, 0.7, color="black", zorder=4))
    ax.add_patch(patches.Rectangle((x_m - 0.5, y_m - 4.1), 1.0, 0.9, edgecolor="#ffd700", facecolor="none", linewidth=3, zorder=5))
    rysuj_elipse(ax, x_m - 2.3, y_m - 2.8, 1.6, 0.8, 140, "#d90429", zorder=3)
    rysuj_elipse(ax, x_m + 2.3, y_m - 2.8, 1.6, 0.8, 40, "#d90429", zorder=3)
    rysuj_kolo(ax, x_m - 2.9, y_m - 2.3, 0.4, "white", zorder=4)
    rysuj_kolo(ax, x_m + 2.9, y_m - 2.3, 0.4, "white", zorder=4)
    rysuj_kolo(ax, x_m - 3.1, y_m - 2.1, 0.35, "#8b5a2b", zorder=3)
    rysuj_kolo(ax, x_m + 3.1, y_m - 2.1, 0.35, "#8b5a2b", zorder=3)
    rysuj_kolo(ax, x_m - 2.5, y_m - 4.5, promien=1.5, kolor="#8b5a2b", zorder=4)
    rysuj_kolo(ax, x_m - 2.2, y_m - 3.5, promien=0.5, kolor="#8b5a2b", zorder=4)
    rysuj_kolo(ax, x_m - 2.2, y_m - 3.5, promien=0.15, kolor="#ffd700", zorder=5)
    rysuj_wielokat(ax, np.array([[x_m - 1.5, y_m - 0.2], [x_m + 1.5, y_m - 0.2], [x_m, y_m - 2.4]]), kolor="#f8f9fa")
    for offset in [-1.2, -0.6, 0.0, 0.6, 1.2]:
        rysuj_kolo(ax, x_m + offset, y_m - 0.4, promien=0.5, kolor="#f8f9fa")
    rysuj_kolo(ax, x_m, y_m, promien=1.2, kolor="#ffdbac")
    rysuj_kolo(ax, x_m - 0.4, y_m + 0.1, promien=0.12, kolor="black")
    rysuj_kolo(ax, x_m + 0.4, y_m + 0.1, promien=0.12, kolor="black")
    rysuj_kolo(ax, x_m - 0.6, y_m - 0.2, promien=0.2, kolor="#ffadad")
    rysuj_kolo(ax, x_m + 0.6, y_m - 0.2, promien=0.2, kolor="#ffadad")
    rysuj_kolo(ax, x_m, y_m - 0.1, promien=0.2, kolor="#e63946")
    rysuj_wielokat(ax, np.array([[x_m - 1.1, y_m + 0.9], [x_m + 1.1, y_m + 0.9], [x_m, y_m + 2.8]]), kolor="#d90429")
    ax.add_patch(patches.Rectangle((x_m - 1.2, y_m + 0.6), 2.4, 0.4, color="#f8f9fa", zorder=4))
    rysuj_kolo(ax, x_m, y_m + 2.8, promien=0.3, kolor="#f8f9fa")

    # Renifer
    x_r, y_r = 2.6, -1.5
    rysuj_wielokat(ax, [[x_r - 1.0, y_r - 4.5], [x_r - 0.6, y_r - 4.5], [x_r - 0.6, y_r - 3.0], [x_r - 1.0, y_r - 3.0]], "#6f4e37")
    rysuj_wielokat(ax, [[x_r + 0.6, y_r - 4.5], [x_r + 1.0, y_r - 4.5], [x_r + 1.0, y_r - 3.0], [x_r + 0.6, y_r - 3.0]], "#6f4e37")
    rysuj_elipse(ax, x_r - 0.8, y_r - 4.6, 0.5, 0.3, 0, "black")
    rysuj_elipse(ax, x_r + 0.8, y_r - 4.6, 0.5, 0.3, 0, "black")
    rysuj_elipse(ax, x_r, y_r - 2.5, 2.6, 1.8, 0, "#8b5a2b")
    rysuj_elipse(ax, x_r - 0.6, y_r - 1.2, 0.8, 1.6, 20, "#8b5a2b")
    rysuj_kolo(ax, x_r - 0.9, y_r - 0.3, promien=0.8, kolor="#8b5a2b")
    rysuj_elipse(ax, x_r - 1.4, y_r - 0.5, 1.0, 0.7, -10, "#8b5a2b")
    rysuj_elipse(ax, x_r - 0.4, y_r + 0.3, 0.3, 0.8, 45, "#8b5a2b")
    rysuj_wielokat(ax, np.array([[x_r - 0.9, y_r + 0.5], [x_r - 1.3, y_r + 1.5], [x_r - 0.8, y_r + 1.2]]), "#5c4033")
    rysuj_wielokat(ax, np.array([[x_r - 0.7, y_r + 0.5], [x_r - 0.3, y_r + 1.5], [x_r - 0.6, y_r + 1.1]]), "#5c4033")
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
        fontsize=14,
        fontweight="bold",
    )
    fig.subplots_adjust(left=0.02, right=0.98, top=0.86, bottom=0.02)
    return fig


miejsce = st.empty()
aktualne_zyczenia = lista_zyczen[st.session_state.nr_zyczen]

fig = zbuduj_scene(
    st.session_state.x_snieg,
    st.session_state.y_snieg,
    st.session_state.rozmiary,
    aktualne_zyczenia,
    scena_tla,
    st.session_state.krok,
    st.session_state.gwiazda_x,
    st.session_state.gwiazda_y,
)
miejsce.pyplot(fig, use_container_width=True)
plt.close(fig)

if start_anim:
    for _ in range(35):
        przesun_snieg(mnoznik_aktywny)
        fig = zbuduj_scene(
            st.session_state.x_snieg,
            st.session_state.y_snieg,
            st.session_state.rozmiary,
            aktualne_zyczenia,
            scena_tla,
            st.session_state.krok,
            st.session_state.gwiazda_x,
            st.session_state.gwiazda_y,
        )
        miejsce.pyplot(fig, use_container_width=True)
        plt.close(fig)
        time.sleep(0.05)
