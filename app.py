import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
import random

# Konfigurasi halaman
st.set_page_config(page_title="Fungsi, Invers, dan Komposisi", layout="wide")

# ========== JUDUL WEB "LidMath" YANG LEBIH BESAR DAN MENONJOL ==========
st.markdown(
    """
    <div style="text-align: center; padding: 20px 0 10px 0;">
        <h1 style="font-size: 72px; font-weight: 900; 
                   background: linear-gradient(135deg, #1e3c72, #2a5298, #00b4d8);
                   -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                   background-clip: text; text-shadow: 4px 4px 12px rgba(0,0,0,0.2);
                   letter-spacing: 2px;">
            LidMath
        </h1>
        <p style="font-size: 20px; color: #2c3e50; margin-top: -10px;">Belajar Matematika Interaktif</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown("<hr style='margin: 0 0 20px 0;'>", unsafe_allow_html=True)

st.title("Belajar Fungsi, Invers, dan Komposisi secara Interaktif")
st.markdown("---")

# Simbol sympy
x = sp.Symbol('x')

# Fungsi plot (sama seperti sebelumnya)
def plot_func(ax, expr, x_range=(-10, 10), label=None, color='blue', linewidth=2, marker_tuples=None):
    x_vals = np.linspace(x_range[0], x_range[1], 500)
    try:
        f = sp.lambdify(x, expr, modules='numpy')
        y_vals = f(x_vals)
        mask = np.isfinite(y_vals)
        ax.plot(x_vals[mask], y_vals[mask], label=label, color=color, linewidth=linewidth)
    except Exception as e:
        ax.text(0, 0, f"Error: {e}", ha='center', va='center', transform=ax.transAxes)
    
    if marker_tuples:
        for mx, my, mcolor, mlabel in marker_tuples:
            if np.isfinite(my):
                ax.plot(mx, my, marker='o', color=mcolor, markersize=8, markeredgecolor='black', label=mlabel)
    
    ax.axhline(0, color='black', linewidth=0.5, linestyle='--', alpha=0.7)
    ax.axvline(0, color='black', linewidth=0.5, linestyle='--', alpha=0.7)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.set_xlim(x_range)
    ax.set_ylim(-15, 15)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.legend()

def plot_inverse_visual(ax, expr, x_range, x_val):
    x_vals = np.linspace(x_range[0], x_range[1], 500)
    try:
        f = sp.lambdify(x, expr, modules='numpy')
        y_vals = f(x_vals)
        mask = np.isfinite(y_vals)
        ax.plot(x_vals[mask], y_vals[mask], label='f(x)', color='blue', linewidth=2)
        ax.plot(x_vals, x_vals, label='y = x', color='red', linestyle='--', linewidth=1.5)
        y_val = f(x_val)
        if np.isfinite(y_val):
            ax.plot(x_val, y_val, 'bo', markersize=8, markeredgecolor='black', label=f'Titik asli ({x_val:.2f}, {y_val:.2f})')
            ax.plot(y_val, x_val, 'go', markersize=8, markeredgecolor='black', label=f'Titik invers ({y_val:.2f}, {x_val:.2f})')
            ax.plot([x_val, y_val], [y_val, x_val], 'k--', linewidth=1, alpha=0.5)
    except Exception as e:
        ax.text(0, 0, f"Error: {e}", ha='center', va='center', transform=ax.transAxes)
    ax.axhline(0, color='black', linewidth=0.5, linestyle='--', alpha=0.7)
    ax.axvline(0, color='black', linewidth=0.5, linestyle='--', alpha=0.7)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.set_xlim(x_range)
    ax.set_ylim(x_range)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.legend()

# Tabs
tabs = st.tabs(["📈 Fungsi", "🔄 Invers Fungsi", "🔗 Komposisi Fungsi", "📝 Latihan Soal"])

# ================== TAB 1: FUNGSI ==================
with tabs[0]:
    st.header("Fungsi")
    with st.expander("📘 Materi: Relasi dan Fungsi"):
        st.markdown("""
        **Relasi** adalah hubungan antara dua himpunan. Contoh: hubungan antara nama siswa dan nilai ulangan.
        
        **Fungsi** adalah relasi khusus yang punya aturan:
        1. Setiap anggota himpunan pertama (domain) harus punya pasangan.
        2. Setiap anggota domain hanya punya **tepat satu** pasangan di himpunan kedua (kodomain).
        
        Contoh: Fungsi $f(x) = 2x$ artinya setiap x dipasangkan dengan 2 kali x.
        """)
        # Diagram sederhana
        fig_diag, ax_diag = plt.subplots(figsize=(6, 4))
        A_elems = [1, 2, 3, 4]
        B_elems = [2, 4, 6, 8]
        circle_A = plt.Circle((-0.5, 0.75), 1.5, fill=False, edgecolor='black', linewidth=2)
        circle_B = plt.Circle((2.5, 0.75), 1.5, fill=False, edgecolor='black', linewidth=2)
        ax_diag.add_patch(circle_A)
        ax_diag.add_patch(circle_B)
        ax_diag.text(-0.5, 1.8, 'A', fontsize=14, ha='center')
        ax_diag.text(2.5, 1.8, 'B', fontsize=14, ha='center')
        for i, a in enumerate(A_elems):
            ax_diag.text(-0.5, 0.75 + (i-1.5)*0.4, str(a), fontsize=12, ha='center', va='center')
        for i, b in enumerate(B_elems):
            ax_diag.text(2.5, 0.75 + (i-1.5)*0.4, str(b), fontsize=12, ha='center', va='center')
        for i, a in enumerate(A_elems):
            b = 2*a
            if b in B_elems:
                j = B_elems.index(b)
                ax_diag.annotate("", xy=(2.5, 0.75 + (j-1.5)*0.4), xytext=(-0.5, 0.75 + (i-1.5)*0.4),
                                 arrowprops=dict(arrowstyle="->", color="blue", lw=1.5))
        ax_diag.set_xlim(-2, 4)
        ax_diag.set_ylim(-1, 2.5)
        ax_diag.set_aspect('equal')
        ax_diag.axis('off')
        st.pyplot(fig_diag)
        st.markdown("Diagram di atas menunjukkan fungsi $f(x)=2x$. Setiap angka di A dipasangkan dengan satu angka di B.")
    
    st.subheader("Contoh Soal")
    st.write("Misal $f(x) = 2x + 3$, maka $f(5) = 2(5) + 3 = 13$.")
    
    st.subheader("Eksplorasi Fungsi")
    col1, col2 = st.columns([2, 1])
    with col1:
        fungsi_str = st.text_input("Masukkan fungsi f(x) dalam variabel x", value="x**2", key="func_tab1")
        try:
            f_expr = sp.sympify(fungsi_str)
            st.latex(f"f(x) = {sp.latex(f_expr)}")
        except:
            st.error("Ekspresi tidak valid. Gunakan sintaks Python, misal: x**2, sin(x), exp(x), dll.")
            f_expr = None
    with col2:
        x_val = st.slider("Pilih nilai x", -10.0, 10.0, value=0.0, step=0.1, key="x_tab1")
    
    if f_expr:
        try:
            f_func = sp.lambdify(x, f_expr, modules='numpy')
            y_val = f_func(x_val)
            if np.isfinite(y_val):
                st.info(f"Nilai f({x_val:.2f}) = {y_val:.2f}")
            else:
                st.warning("Fungsi tidak terdefinisi di titik tersebut.")
        except:
            st.error("Gagal mengevaluasi fungsi.")
    
    fig, ax = plt.subplots(figsize=(10, 5))
    if f_expr:
        try:
            y_val = f_func(x_val) if 'f_func' in locals() else None
            markers = [(x_val, y_val, 'red', f'Titik ({x_val:.2f}, {y_val:.2f})')] if y_val is not None and np.isfinite(y_val) else None
            plot_func(ax, f_expr, x_range=(-10, 10), label='f(x)', color='blue', marker_tuples=markers)
        except:
            ax.text(0.5, 0.5, "Gagal memplot fungsi", ha='center', va='center', transform=ax.transAxes)
    st.pyplot(fig)

# ================== TAB 2: INVERS FUNGSI ==================
with tabs[1]:
    st.header("Invers Fungsi")
    with st.expander("📘 Materi: Apa itu Invers Fungsi?"):
        st.markdown("""
        **Invers** adalah kebalikan dari fungsi.
        
        Misalnya, fungsi $f$ mengubah 2 menjadi 5. Maka inversnya, $f^{-1}$, akan mengubah 5 kembali menjadi 2.
        
        Cara mencari invers:
        1. Tulis $y = f(x)$.
        2. Tukar $x$ dan $y$ (anggap $x$ sebagai hasil, $y$ sebagai yang dicari).
        3. Selesaikan persamaan untuk $y$.
        4. Ganti $y$ dengan $f^{-1}(x)$.
        
        Contoh: $f(x) = 2x + 3$
        - $y = 2x + 3$
        - Tukar: $x = 2y + 3$
        - Selesaikan: $x - 3 = 2y \Rightarrow y = \frac{x-3}{2}$
        - Jadi $f^{-1}(x) = \frac{x-3}{2}$
        
        Periksa: $f(5)=13$, dan $f^{-1}(13)=5$. Kembali ke awal.
        """)
    st.subheader("Contoh Soal")
    st.write("Diketahui $f(x) = 2x + 3$. Tentukan $f^{-1}(x)$ dan hitung $f^{-1}(13)$.")
    st.latex(r"f^{-1}(x) = \frac{x-3}{2}")
    st.latex(r"f^{-1}(13) = \frac{13-3}{2} = \frac{10}{2} = 5")
    st.success("Hasilnya 5, cocok dengan input awal f(5)=13.")
    
    st.subheader("Eksplorasi Invers")
    col1, col2 = st.columns([2, 1])
    with col1:
        fungsi_str = st.text_input("Masukkan fungsi f(x)", value="2*x + 3", key="func_tab2")
        try:
            f_expr = sp.sympify(fungsi_str)
            st.latex(f"f(x) = {sp.latex(f_expr)}")
        except:
            st.error("Ekspresi tidak valid.")
            f_expr = None
    with col2:
        x_val = st.slider("Pilih nilai x", -10.0, 10.0, value=0.0, step=0.1, key="x_tab2")
    
    if f_expr:
        try:
            f_func = sp.lambdify(x, f_expr, modules='numpy')
            y_val = f_func(x_val)
            if np.isfinite(y_val):
                st.info(f"Nilai f({x_val:.2f}) = {y_val:.2f}")
                st.info(f"Titik invers ({y_val:.2f}, {x_val:.2f})")
            else:
                st.warning("Fungsi tidak terdefinisi di titik tersebut.")
        except:
            st.error("Gagal mengevaluasi fungsi.")
    
    fig, ax = plt.subplots(figsize=(10, 5))
    if f_expr:
        plot_inverse_visual(ax, f_expr, x_range=(-10, 10), x_val=x_val)
    st.pyplot(fig)

# ================== TAB 3: KOMPOSISI FUNGSI ==================
with tabs[2]:
    st.header("Komposisi Fungsi")
    with st.expander("📘 Materi: Menggabungkan Dua Fungsi"):
        st.markdown("""
        **Apa itu komposisi fungsi?**
        
        Komposisi fungsi adalah melakukan dua fungsi secara berurutan.
        Misalnya kita punya dua fungsi:
        - Fungsi **g**: mengubah angka x menjadi angka lain.
        - Fungsi **f**: mengubah angka hasil dari g menjadi angka baru.
        
        Kalau kita ingin langsung mengubah x menjadi angka akhir, kita bisa menggabungkannya. Gabungan ini ditulis $(f \circ g)(x)$, dibaca "f bundaran g".
        
        **Cara menghitung:**
        1. Hitung dulu $g(x)$. Hasilnya kita sebut sementara.
        2. Masukkan hasil sementara itu ke fungsi $f$.
        
        Jadi, $(f \circ g)(x) = f(g(x))$.
        
        **Contoh dengan angka:**
        
        Ambil:
        - $g(x) = x + 1$   (fungsi g: tambah 1)
        - $f(x) = x^2$      (fungsi f: kuadratkan)
        
        Hitung $(f \circ g)(2)$:
        - Langkah 1: $g(2) = 2 + 1 = 3$
        - Langkah 2: $f(3) = 3^2 = 9$
        - Jadi $(f \circ g)(2) = 9$.
        
        Perhatikan: urutan penting! Kalau dibalik jadi $(g \circ f)(2)$:
        - $f(2) = 4$
        - $g(4) = 5$
        - Hasilnya 5, berbeda dengan 9.
        
        **Syarat komposisi:**  
        Hasil dari $g(x)$ harus bisa dimasukkan ke fungsi $f$. Artinya, $g(x)$ harus berada di daerah asal (domain) $f$.
        """)
    
    st.subheader("Contoh Soal")
    st.write("Diketahui $f(x) = x^2$ dan $g(x) = x + 1$. Tentukan $(f \circ g)(x)$ dan hitung $(f \circ g)(2)$.")
    st.latex(r"(f \circ g)(x) = f(g(x)) = f(x+1) = (x+1)^2")
    st.latex(r"(f \circ g)(2) = (2+1)^2 = 9")
    
    st.subheader("Coba Langsung!")
    col1, col2 = st.columns(2)
    with col1:
        f_str = st.text_input("Masukkan fungsi f(x)", value="x**2", key="f_tab3")
        try:
            f_expr = sp.sympify(f_str)
            st.latex(f"f(x) = {sp.latex(f_expr)}")
        except:
            st.error("Ekspresi f tidak valid.")
            f_expr = None
    with col2:
        g_str = st.text_input("Masukkan fungsi g(x)", value="x + 1", key="g_tab3")
        try:
            g_expr = sp.sympify(g_str)
            st.latex(f"g(x) = {sp.latex(g_expr)}")
        except:
            st.error("Ekspresi g tidak valid.")
            g_expr = None
    
    x_val = st.slider("Pilih nilai x", -10.0, 10.0, value=0.0, step=0.1, key="x_tab3")
    
    if f_expr and g_expr:
        try:
            f_func = sp.lambdify(x, f_expr, modules='numpy')
            g_func = sp.lambdify(x, g_expr, modules='numpy')
            g_val = g_func(x_val)
            fg_val = f_func(g_val) if np.isfinite(g_val) else np.nan
            
            st.info(f"**Langkah 1:**  Hitung g({x_val:.2f}) = {g_val:.2f}")
            if np.isfinite(g_val):
                st.info(f"**Langkah 2:**  Masukkan ke f: f({g_val:.2f}) = {fg_val:.2f}")
                st.success(f"**Hasil akhir (f ∘ g)({x_val:.2f}) = {fg_val:.2f}")
            else:
                st.warning("g(x) tidak terdefinisi. Komposisi tidak bisa dihitung.")
        except:
            st.error("Gagal mengevaluasi fungsi. Periksa penulisan (contoh: x**2, sin(x), exp(x)).")
        
        # Plot grafik
        fig, ax = plt.subplots(figsize=(10, 5))
        try:
            x_vals = np.linspace(-10, 10, 500)
            y_f = f_func(x_vals)
            mask_f = np.isfinite(y_f)
            ax.plot(x_vals[mask_f], y_f[mask_f], label='f(x)', color='blue', linewidth=2)
        except:
            pass
        try:
            y_g = g_func(x_vals)
            mask_g = np.isfinite(y_g)
            ax.plot(x_vals[mask_g], y_g[mask_g], label='g(x)', color='green', linewidth=2)
        except:
            pass
        try:
            y_fg = f_func(g_func(x_vals))
            mask_fg = np.isfinite(y_fg)
            ax.plot(x_vals[mask_fg], y_fg[mask_fg], label='f∘g(x)', color='red', linewidth=2)
        except:
            pass
        
        markers = []
        try:
            g_val = g_func(x_val)
            fg_val = f_func(g_val)
            if np.isfinite(g_val):
                markers.append((x_val, g_val, 'green', f'g({x_val:.2f})'))
            if np.isfinite(fg_val):
                markers.append((x_val, fg_val, 'red', f'f∘g({x_val:.2f})'))
        except:
            pass
        if markers:
            for mx, my, mcolor, mlabel in markers:
                ax.plot(mx, my, marker='o', color=mcolor, markersize=8, markeredgecolor='black', label=mlabel)
        
        ax.axhline(0, color='black', linewidth=0.5, linestyle='--', alpha=0.7)
        ax.axvline(0, color='black', linewidth=0.5, linestyle='--', alpha=0.7)
        ax.grid(True, linestyle='--', alpha=0.6)
        ax.set_xlim(-10, 10)
        ax.set_ylim(-15, 15)
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        ax.legend()
        st.pyplot(fig)
        
        st.caption("""
        **Warna pada grafik:**
        - **Biru:** fungsi f(x)
        - **Hijau:** fungsi g(x)
        - **Merah:** hasil komposisi f∘g(x)
        - **Titik hijau:** nilai g(x) untuk x yang dipilih
        - **Titik merah:** nilai f∘g(x) untuk x yang dipilih
        """)
    else:
        st.warning("Masukkan fungsi f dan g terlebih dahulu.")

# ================== TAB 4: LATIHAN SOAL (PILIHAN DIACAK) ==================
with tabs[3]:
    st.header("Latihan Soal Pilihan Ganda")
    
    # Kumpulan soal dengan penyelesaian
    soal_list = [
        {
            "soal": "Jika $f(x) = 2x + 5$, maka nilai $f(3)$ adalah...",
            "pilihan": ["11", "8", "6", "13"],
            "jawaban": "11",
            "penyelesaian": "Substitusi x = 3 ke dalam f(x) = 2x + 5:\n\n$f(3) = 2(3) + 5 = 6 + 5 = 11$."
        },
        {
            "soal": "Invers dari fungsi $f(x) = 3x - 2$ adalah...",
            "pilihan": ["$\\frac{x+2}{3}$", "$\\frac{x-2}{3}$", "$3x+2$", "$\\frac{x}{3}+2$"],
            "jawaban": "$\\frac{x+2}{3}$",
            "penyelesaian": "Misal $y = 3x - 2$. Tukar $x$ dan $y$: $x = 3y - 2$. Selesaikan untuk $y$: $x + 2 = 3y \\Rightarrow y = \\frac{x+2}{3}$. Jadi $f^{-1}(x) = \\frac{x+2}{3}$."
        },
        {
            "soal": "Jika $f(x) = x^2$ dan $g(x) = x+1$, maka $(f \\circ g)(2)$ adalah...",
            "pilihan": ["9", "5", "7", "4"],
            "jawaban": "9",
            "penyelesaian": "Hitung $g(2) = 2 + 1 = 3$. Kemudian $f(3) = 3^2 = 9$. Jadi $(f \\circ g)(2) = 9$."
        },
        {
            "soal": "Diketahui $f(x) = \\frac{1}{x}$, $x \\neq 0$. Nilai $f(2)$ adalah...",
            "pilihan": ["0.5", "2", "1", "0.25"],
            "jawaban": "0.5",
            "penyelesaian": "Substitusi x = 2: $f(2) = \\frac{1}{2} = 0.5$."
        },
        {
            "soal": "Fungsi $f(x) = x^2 - 4x + 4$ dapat ditulis sebagai...",
            "pilihan": ["$(x-2)^2$", "$(x+2)^2$", "$(x-4)^2$", "$x(x-4)$"],
            "jawaban": "$(x-2)^2$",
            "penyelesaian": "$x^2 - 4x + 4 = (x-2)^2$ (rumus kuadrat sempurna)."
        },
    ]
    
    # Fungsi untuk mengambil soal acak dengan pilihan diacak
    def get_random_soal():
        soal = random.choice(soal_list)
        # Salin daftar pilihan dan acak urutannya
        pilihan_acak = soal['pilihan'].copy()
        random.shuffle(pilihan_acak)
        return {
            'soal': soal['soal'],
            'pilihan': pilihan_acak,
            'jawaban': soal['jawaban'],
            'penyelesaian': soal['penyelesaian']
        }
    
    # Inisialisasi session state
    if 'soal_acak' not in st.session_state:
        st.session_state.soal_acak = get_random_soal()
        st.session_state.radio_key = random.randint(0, 1000)
    
    # Tombol refresh soal
    if st.button("🔄 Soal Baru"):
        st.session_state.soal_acak = get_random_soal()
        st.session_state.radio_key = random.randint(0, 1000)
    
    soal = st.session_state.soal_acak
    st.markdown(f"**Soal:** {soal['soal']}")
    
    # Radio button dengan kunci dinamis dan tanpa pilihan default
    jawaban_user = st.radio(
        "Pilih jawaban:",
        soal['pilihan'],
        key=f"jawaban_{st.session_state.radio_key}",
        index=None
    )
    
    # Tombol cek jawaban
    if st.button("Cek Jawaban"):
        if jawaban_user is None:
            st.warning("Silakan pilih jawaban terlebih dahulu.")
        else:
            if jawaban_user == soal['jawaban']:
                st.success("✅ Benar!")
            else:
                st.error(f"❌ Salah. Jawaban yang benar adalah {soal['jawaban']}.")
            # Tampilkan penyelesaian
            with st.expander("Lihat Penyelesaian"):
                st.markdown(soal['penyelesaian'])

st.markdown("---")