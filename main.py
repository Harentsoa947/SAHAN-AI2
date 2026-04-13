import customtkinter as ctk
from PIL import Image, ImageTk
from tkinter import filedialog
from overlay import LoadingOverlay


# Configuration du thème
ctk.set_appearance_mode("dark")

class SahanApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sahan'AI")
        self.width = 900
        self.height = 500
        self.geometry(f"{self.width}x{self.height}")
        self.resizable(False, False)

        # --- LOGIQUE DE CHARGEMENT D'IMAGES ---
        def get_cover_image(img_path, target_w, target_h):
            img = Image.open(img_path)
            img_w, img_h = img.size
            ratio = max(target_w/img_w, target_h/img_h)
            new_w, new_h = int(img_w * ratio), int(img_h * ratio)
            img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
            left = (new_w - target_w) / 2
            top = (new_h - target_h) / 2
            return img.crop((left, top, left + target_w, top + target_h))

        half_w = self.width // 2
        try:
            self.img_left = ImageTk.PhotoImage(get_cover_image("images/fruits.png", half_w, self.height))
            self.img_right = ImageTk.PhotoImage(get_cover_image("images/technology.png", half_w, self.height))
            logo_raw = Image.open("images/logo.png").resize((120, 120), Image.Resampling.LANCZOS)
            self.logo_img = ImageTk.PhotoImage(logo_raw)
        except Exception as e:
            print(f"Erreur images : {e}")
            self.img_left = self.img_right = self.logo_img = None

        # --- CANVAS ET BACKGROUND ---
        self.canvas = ctk.CTkCanvas(self, width=self.width, height=self.height, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        if self.img_left:
            self.canvas.create_image(0, 0, image=self.img_left, anchor="nw")
            self.canvas.create_image(half_w, 0, image=self.img_right, anchor="nw")

        # Logo et Textes
        self.canvas.create_image(self.width * 0.5, 90, image=self.logo_img)
        self.canvas.create_text(
            self.width * 0.5, 210, 
            text="Une solution rapide et pratique pour identifier chaque fruit",
            font=("Inter", 22, "bold"), fill="white", width=800, justify="center"
        )
        self.canvas.create_text(
            self.width * 0.5, 270, 
            text="Scannez, identifiez, découvrez les fruits grâce à l’IA.",
            font=("Inter", 14), fill="white"
        )

        # --- INITIALISATION DE L'OVERLAY (C'est lui qui crée le carré blanc) ---
        self.overlay = LoadingOverlay(self.canvas, self.width, self.height)
        
        # --- BOUTONS ---
        self.btn_scanner = ctk.CTkButton(
            master=self, text="SCANNER", width=140, height=45, corner_radius=8,
            fg_color="#209969", hover_color="#1E8449", font=("Roboto Medium", 14),
            command=self.action_scanner
        )
        self.btn_scanner.place(relx=0.35, rely=0.72, anchor="center")

        self.btn_import = ctk.CTkButton(
            master=self, text="IMPORTER IMAGE", width=140, height=45, corner_radius=8,
            fg_color="#209969", hover_color="#1E8449", font=("Roboto Medium", 14),
            command=self.action_import
        )
        self.btn_import.place(relx=0.65, rely=0.72, anchor="center")

    # --- MÉTHODES ---
    def action_scanner(self):
        print("Lancement du scanner...")

    def action_import(self):
        chemin = filedialog.askopenfilename(
            title="Choisir une image de fruit",
            filetypes=[("Images", "*.png *.jpg *.jpeg *.gif")]
        )
        if chemin:
            # Cacher bouton
            self.btn_scanner.place_forget()
            self.btn_import.place_forget()

            # On appelle l'overlay pour afficher le CARRE BLANC et le CHARGEMENT
            self.overlay.show_loading()

            # Simulation de 5 secondes
            self.after(5000, self.afficher_resultat_simulation)

    def afficher_resultat_simulation(self):
        self.overlay.show_result("POMME")

        self.after(4000, self.restaurer_boutons)

    def restaurer_boutons(self):
        # On efface l'overlay
        self.overlay.hide_all()
        
        # On remet les boutons
        self.btn_scanner.place(relx=0.35, rely=0.72, anchor="center")
        self.btn_import.place(relx=0.65, rely=0.72, anchor="center")

if __name__ == "__main__":
    app = SahanApp()
    app.mainloop()