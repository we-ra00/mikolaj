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


# Stan aplikacji (życzenia i pozycja śniegu)
if "nr_zyczen" not in st.session_state:
    st.session_state.nr_zyczen = 0

liczba_platkow = 120
if "x_snieg" not in st.session_state or "y_snieg" not in st.session_state:
    st.session_state.x_snieg = np.random.uniform(-10, 10, liczba_platkow)
    st.session_state.y_snieg = np.random.uniform(-10, 10, liczba_platkow)

rozmiary = np.random.uniform(10, 40, liczba_platkow)
predkosc_opadania = np.random.uniform(0.15, 0.35, liczba_platkow)

lista_zyczen = [
    "Wesołych Świąt od Mikołaja i Rudolfa!",
    "Śnieżnych, spokojnych i radosnych Świąt!",
    "Szczęśliwego Nowego Roku i mnóstwa prezentów!",
]

# Przyciski sterujące
col1, col2, col3, col4 = st.columns(4)
with col1:
    start_btn = st.button("Uruchom animację")
with col2:
    snieg_btn = st.button("Zamieć śnieżna")
with col3:
    reset_btn = st.button("Resetuj śnieg")
with col4:
    zyczenia_btn = st.button("Zmień życzenia")

if zyczenia_btn:
    st.session_state.nr_zyczen = (st.session_state.nr_zyczen + 1) % len(lista_zyczen)

if reset_btn:
    st.session_state.x_snieg = np.random.uniform(-10, 10, liczba_platkow)
    st.session_state.y_snieg = np.random.uniform(-10, 10, liczba_platkow)

predkosc_mnoznik = st.slider("Prędkość opadania śniegu", 0.5, 3.0, 1.0, 0.25)
mnoznik_aktywny = 2.5 if snieg_btn else predkosc_mnoznik


def zbuduj_scene(x_sn, y_sn, tekst_zyczen):
    fig, ax = plt.subplots(figsize=(8, 8))
    fig.patch.set_facecolor("#0b132b")
    ax.set_facecolor("#0b132b")

    # Śnieg
    ax.scatter(
        x_sn, y_sn, color="white", s=rozmiary, alpha=0.7, edgecolors="none", zorder=1
    )

    # --- RYSOWANIE ŚWIĘTEGO MIKOŁAJA ---
    x_m = -2.0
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
    x_r = 3.5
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


placeholder = st.empty()
aktualne_zyczenia = lista_zyczen[st.session_state.nr_zyczen]

fig = zbuduj_scene(st.session_state.x_snieg, st.session_state.y_snieg, aktualne_zyczenia)
placeholder.pyplot(fig, use_container_width=True)
plt.close(fig)

if start_btn:
    for _ in range(60):
        st.session_state.y_snieg = st.session_state.y_snieg - predkosc_opadania * mnoznik_aktywny
        for i in range(liczba_platkow):
            if st.session_state.y_snieg[i] < -10:
                st.session_state.y_snieg[i] = random.uniform(10, 11)
                st.session_state.x_snieg[i] = random.uniform(-10, 10)

        fig = zbuduj_scene(st.session_state.x_snieg, st.session_state.y_snieg, aktualne_zyczenia)
        placeholder.pyplot(fig, use_container_width=True)
        plt.close(fig)
        time.sleep(0.05)
