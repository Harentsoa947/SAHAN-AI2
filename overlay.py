import customtkinter as ctk

class LoadingOverlay:
    def __init__(self, parent_canvas, width, height):
        self.canvas = parent_canvas
        self.w = width
        self.h = height
        self.is_loading = False
        self.angle = 0
        
        # Dimensions de la carte centrale (blanche)
        self.card_w = 400
        self.card_h = 300
        self.card_x = (self.w - self.card_w) / 2
        self.card_y = (self.h - self.card_h) / 2
        
        # Coordonnées du centre pour les icônes
        self.center_x = self.w / 2
        self.center_y = self.h / 2
        
        # Stockage des IDs des éléments pour pouvoir les effacer
        self.elements = []

    def draw_rounded_rectangle(self, x, y, w, h, radius, **kwargs):
        """Dessine un rectangle avec des coins arrondis sur le Canvas"""
        points = [
            x+radius, y, x+w-radius, y, x+w, y, x+w, y+radius,
            x+w, y+h-radius, x+w, y+h, x+w-radius, y+h, x+radius, y+h,
            x, y+h, x, y+h-radius, x, y+h-radius, x, y+radius, x, y, x+radius, y
        ]
        return self.canvas.create_polygon(points, smooth=True, **kwargs)

    def show_loading(self):
        """Affiche la phase de chargement (Simule l'image 1)"""
        self.hide_all()
        self.is_loading = True
        
        # 1. Carte Blanche
        card = self.draw_rounded_rectangle(self.card_x, self.card_y, self.card_w, self.card_h, radius=25, fill="white")
        self.elements.append(card)
        
        # 2. Texte "chargement..."
        txt = self.canvas.create_text(
            self.center_x, self.card_y + 60,
            text="chargement...", font=("Inter", 24, "bold"), fill="#209969"
        )
        self.elements.append(txt)
        
        # 3. Loader Circulaire
        # Fond du cercle (gris)
        bg_circle = self.canvas.create_arc(
            self.center_x - 45, self.center_y, 
            self.center_x + 45, self.center_y + 90,
            start=0, extent=359, width=8, style="arc", outline="#E0E0E0"
        )
        # Partie qui tourne (vert)
        self.loader_arc = self.canvas.create_arc(
            self.center_x - 45, self.center_y, 
            self.center_x + 45, self.center_y + 90,
            start=0, extent=90, width=8, style="arc", outline="#209969"
        )
        self.elements.extend([bg_circle, self.loader_arc])
        
        self._animate_loader()

    def _animate_loader(self):
        """Animation de rotation du cercle"""
        if self.is_loading:
            self.angle = (self.angle + 12) % 360
            self.canvas.itemconfig(self.loader_arc, start=self.angle)
            self.canvas.after(40, self._animate_loader)

    def show_result(self, fruit_name="POMME"):
        """Affiche le résultat final (Simule l'image 2)"""
        self.is_loading = False
        self.hide_all()
        
        # 1. Texte d'introduction au-dessus de la carte
        intro = self.canvas.create_text(
            self.center_x, self.card_y - 30,
            text="cette image est une :", font=("Inter", 18, "bold"), fill="white"
        )
        self.elements.append(intro)
        
        # 2. Carte Blanche
        card = self.draw_rounded_rectangle(self.card_x, self.card_y, self.card_w, self.card_h, radius=25, fill="white")
        self.elements.append(card)
        
        # 3. Nom du fruit (Vert)
        res_txt = self.canvas.create_text(
            self.center_x, self.card_y + 70,
            text=fruit_name, font=("Inter", 32, "bold"), fill="#209969"
        )
        self.elements.append(res_txt)
        
        # 4. Icône Play (Cercle + Triangle)
        play_circle = self.canvas.create_oval(
            self.center_x - 35, self.center_y, 
            self.center_x + 35, self.center_y + 70, 
            width=3, outline="#333333"
        )
        # Coordonnées du triangle
        tri_pts = [self.center_x-10, self.center_y+20, self.center_x-10, self.center_y+50, self.center_x+18, self.center_y+35]
        play_tri = self.canvas.create_polygon(tri_pts, fill="#333333")
        self.elements.extend([play_circle, play_tri])
        
        # 5. Barre de progression en bas (Grise et Verte)
        prog_bg = self.canvas.create_rectangle(
            self.center_x - 80, self.card_y + 240, 
            self.center_x + 80, self.card_y + 252, 
            fill="#E0E0E0", outline=""
        )
        prog_fg = self.canvas.create_rectangle(
            self.center_x - 80, self.card_y + 240, 
            self.center_x - 10, self.card_y + 252, 
            fill="#209969", outline=""
        )
        self.elements.extend([prog_bg, prog_fg])

    def hide_all(self):
        self.is_loading = False
        for item in self.elements:
            self.canvas.delete(item)
        self.elements = []