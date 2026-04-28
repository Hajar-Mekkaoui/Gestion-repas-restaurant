import sqlite3  # Module pour travailler avec la base de données SQLite
import os  # Module pour interagir avec le système d'exploitation
from tkinter import *  # Importation de tous les modules de tkinter pour créer l'interface graphique
from tkinter import ttk  # Module pour des widgets contenant des styles
from tkinter import messagebox  # Pour afficher des boîtes de dialogue
from PIL import Image, ImageTk  # Bibliothèque pour manipuler des images


class RepasApp:
    def __init__(self, root):
        self.root = root  # La fenêtre principale de l'application
        self.root.title("Restaurant DH")  # Titre de la fenêtre
        self.root.geometry("1000x800")  # Dimension de la fenêtre
        self.root.configure(bg="#fefefe")  # Couleur de fond de la fenêtre

        self.conn = sqlite3.connect("repas.db")  # Connexion à la base de données SQLite
        self.create_db()  # Appelle la fonction pour créer les tables dans la base de données

        self.username_var = StringVar()  # Variable pour stocker le nom d'utilisateur
        self.password_var = StringVar()  # Variable pour stocker le mot de passe

        self.home_screen()  # Initialisation de l'écran d'accueil

    def create_db(self):
        # Crée les tables dans la base de données si elles n'existent pas dé
        c = self.conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS contributions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT,
                prenom TEXT,
                categorie TEXT,
                quantite INTEGER
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS configuration (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                nb_participants INTEGER
            )
        ''')
        # Insérer une ligne dans la table configuration si elle n'existe pas
        c.execute("INSERT OR IGNORE INTO configuration (id, nb_participants) VALUES (1, 0)")
        self.conn.commit()  # Applique les changements

    def home_screen(self):
        # Réinitialiser les champs de connexion
        self.username_var.set("")
        self.password_var.set("")
        self.clear_screen()  # Effacer tous les widgets de la fenêtre
        # Afficher le message de bienvenue
        Label(self.root, text="Bienvenue au Restaurant DH", font=("Arial", 24, "bold"), bg="#fefefe", fg="#2c3e50").pack(pady=100)
        Label(self.root, text="Cliquez ci-dessous pour accéder à l'espace administrateur", bg="#fefefe", font=("Arial", 14)).pack(pady=10)
        Button(self.root, text="Connexion Admin", bg="#3498db", fg="white", font=("Arial", 12, "bold"), command=self.login_screen).pack(pady=20)

    def login_screen(self):
        # Efface l'écran et affiche les éléments de connexion
        self.clear_screen()
        
        # Ajout du commentaire avec les identifiants de test
        credentials_frame = Frame(self.root, bg="#fefefe")
        credentials_frame.pack(pady=(10, 0))
        Label(credentials_frame, 
              text="Pour les enseignants de l'UT2J :\nIdentifiant : admin\nMot de passe : admin123", 
              bg="#fefefe", 
              fg="gray",
              font=("Arial", 10, "italic")).pack()
        
        Label(self.root, text="Connexion Admin", font=("Arial", 18, "bold"), bg="#fefefe", fg="#2c3e50").pack(pady=30)
        Label(self.root, text="Identifiant :", bg="#fefefe").pack()
        Entry(self.root, textvariable=self.username_var, font=("Arial", 12)).pack(pady=5)
        Label(self.root, text="Mot de passe :", bg="#fefefe").pack()
        Entry(self.root, textvariable=self.password_var, show="*", font=("Arial", 12)).pack(pady=5)
        Button(self.root, text="Se connecter", bg="#3498db", fg="white", width=15, font=("Arial", 10, "bold"), command=self.check_login).pack(pady=20)
        Button(self.root, text="Retour", bg="#e74c3c", fg="white", font=("Arial", 10), command=self.home_screen).pack(pady=10)

    def check_login(self):
        # Vérifie les identifiants de connexion
        if self.username_var.get() == "admin" and self.password_var.get() == "admin123":
            self.main_screen()  # Accède à l'écran principal si les identifiants sont corrects
        else:
            messagebox.showerror("Erreur", "Identifiants incorrects")  # Affiche une erreur si les identifiants sont incorrects

    def clear_screen(self):
        # Efface tous les widgets de la fenêtre
        for widget in self.root.winfo_children():
            widget.destroy()

    def main_screen(self):
        self.clear_screen()  # Effacer l'écran avant d'afficher le contenu principal
        self.setup_menu()  # Configurer le menu
        self.init_variables()  # Initialiser les variables utilisées dans l'application
        self.create_main_frame()  # Créer le cadre principal de l'application

    def setup_menu(self):
        # Configuration du menu du haut
        menubar = Menu(self.root)  # Créer une barre de menu
        compte_menu = Menu(menubar, tearoff=0)  # Sous-menu pour le compte
        compte_menu.add_command(label="Se déconnecter", command=self.home_screen)  # Option pour se déconnecter
        menubar.add_cascade(label="Compte", menu=compte_menu)  # Ajouter le sous-menu à la barre de menu
        self.root.config(menu=menubar)  # Configurer le menu principal de la fenêtre

    def init_variables(self):
        # Initialisation des variables utilisées pour stocker les informations des utilisateurs
        self.categories = ["entrée", "plat", "dessert", "boisson"]  # Catégories des plats
        self.nb_participants = IntVar()  # Variable pour le nombre de participants
        self.nom = StringVar()  # Le nom de la contribution
        self.prenom = StringVar()  # Le prénom de la contribution
        self.categorie = StringVar(value=self.categories[0])  # La catégorie de la contribution
        self.quantite = IntVar(value=1)  # La quantité par défaut à 1

        c = self.conn.cursor()  # Crée un curseur pour interagir avec la base de données
        # Récupérer le nombre actuel de participants
        c.execute("SELECT nb_participants FROM configuration WHERE id=1")
        self.nb_participants.set(c.fetchone()[0])  # Met à jour la variable nb_participants

    def create_main_frame(self):
        # Création de la structure principale de l'interface graphique
        self.root.grid_columnconfigure(0, weight=1)  # Configure la première colonne pour étendre
        self.root.grid_rowconfigure(1, weight=1)  # Configure la première ligne pour étendre

        header_frame = Frame(self.root, bg="#2c3e50", padx=10, pady=10)  # Cadre d'en-tête
        header_frame.grid(row=0, column=0, sticky="ew")  # Place le cadre d'en-tête
        Label(header_frame, text="Restaurant DH", font=("Arial", 20, "bold"), bg="#2c3e50", fg="white").pack(side=LEFT)
        Label(header_frame, text="Organisation du repas", font=("Arial", 14), bg="#2c3e50", fg="white").pack(side=LEFT, padx=20)

        main_frame = Frame(self.root, bg="#fefefe", padx=20, pady=20)  # Cadre principal de contenu
        main_frame.grid(row=1, column=0, sticky="nsew")  # Placement du cadre principal
        main_frame.grid_columnconfigure(0, weight=1)  # Configure la première colonne pour étendre
        main_frame.grid_rowconfigure(3, weight=1)  # Configure la troisième ligne pour étendre

        # Créer différentes sections du cadre principal
        self.create_config_frame(main_frame)  # Cadre de configuration
        self.create_add_frame(main_frame)  # Cadre pour ajouter un élément
        self.create_image_frame(main_frame)  # Cadre pour les images des catégories
        self.create_entries_frame(main_frame)  # Cadre pour les entrées (contributions)
        self.create_repartition_frame(main_frame)  # Cadre pour la répartition des contributions

        self.load_data()  # Charger les données dans la table

    def create_config_frame(self, main_frame):
        # Cadre pour configurer le nombre de participants
        config_frame = Frame(main_frame, bg="#f8f9fa", padx=15, pady=15, relief=GROOVE, bd=2)
        config_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
        Label(config_frame, text="Nombre de participants :", bg="#f8f9fa", font=("Arial", 11, "bold")).grid(row=0, column=0, padx=5, sticky="w")
        Entry(config_frame, textvariable=self.nb_participants, width=10, font=("Arial", 11)).grid(row=0, column=1, padx=5)
        Button(config_frame, text="Valider", bg="#3498db", fg="white", font=("Arial", 10), command=self.update_repartition).grid(row=0, column=2, padx=10)

    def create_add_frame(self, main_frame):
        # Cadre pour ajouter un nouvel élément (contribution)
        add_frame = Frame(main_frame, bg="#f8f9fa", padx=15, pady=15, relief=GROOVE, bd=2)
        add_frame.grid(row=1, column=0, sticky="ew", pady=(0, 20))

        # Éléments du cadre d'ajout
        Label(add_frame, text="Ajouter un élément :", bg="#f8f9fa", font=("Arial", 11, "bold")).grid(row=0, column=0, columnspan=5, sticky="w", pady=(0, 10))
        Label(add_frame, text="Prénom :", bg="#f8f9fa").grid(row=1, column=0, padx=2)
        Entry(add_frame, textvariable=self.prenom, width=15, font=("Arial", 11)).grid(row=1, column=1, padx=2)
        Label(add_frame, text="Nom :", bg="#f8f9fa").grid(row=1, column=2, padx=2)
        Entry(add_frame, textvariable=self.nom, width=15, font=("Arial", 11)).grid(row=1, column=3, padx=2)
        Label(add_frame, text="Catégorie :", bg="#f8f9fa").grid(row=1, column=4, padx=2)
        OptionMenu(add_frame, self.categorie, *self.categories).grid(row=1, column=5, padx=2)
        Label(add_frame, text="Quantité :", bg="#f8f9fa").grid(row=1, column=6, padx=2)
        Entry(add_frame, textvariable=self.quantite, width=5, font=("Arial", 11)).grid(row=1, column=7, padx=2)
        Button(add_frame, text="Ajouter", bg="#27ae60", fg="white", font=("Arial", 10, "bold"), command=self.ajouter).grid(row=1, column=8, padx=10)

    def create_image_frame(self, main_frame):
        # Cadre pour afficher les images des catégories
        self.image_frame = Frame(main_frame, bg="#fefefe", pady=10)
        self.image_frame.grid(row=2, column=0, sticky="ew", pady=(0, 20))
        self.load_images()  # Charger les images

    def create_entries_frame(self, main_frame):
        # Cadre pour afficher les contributions dans un tableau
        entries_frame = Frame(main_frame, bg="#fefefe")
        entries_frame.grid(row=3, column=0, sticky="nsew")

        # Créer un tableau pour afficher les contributions
        self.tableau = ttk.Treeview(entries_frame, columns=("Prenom", "Nom", "Categorie", "Quantite", "Action"), show="headings", height=15)
        self.tableau.heading("Prenom", text="Prénom", anchor=W)  # En-tête pour le prénom
        self.tableau.heading("Nom", text="Nom", anchor=W)  # En-tête pour le nom
        self.tableau.heading("Categorie", text="Catégorie", anchor=W)  # En-tête pour la catégorie
        self.tableau.heading("Quantite", text="Quantité", anchor=CENTER)  # En-tête pour la quantité
        self.tableau.heading("Action", text="Action", anchor=CENTER)  # En-tête pour l'action

        # Configurer la largeur des colonnes
        self.tableau.column("Prenom", width=180)
        self.tableau.column("Nom", width=180)
        self.tableau.column("Categorie", width=160)
        self.tableau.column("Quantite", width=100, anchor=CENTER)
        self.tableau.column("Action", width=120, anchor=CENTER)

        # Créer des barres de défilement pour le tableau
        y_scroll = ttk.Scrollbar(entries_frame, orient="vertical", command=self.tableau.yview)
        x_scroll = ttk.Scrollbar(entries_frame, orient="horizontal", command=self.tableau.xview)
        self.tableau.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)

        # Placer le tableau et les barres de défilement
        self.tableau.grid(row=0, column=0, sticky="nsew")
        y_scroll.grid(row=0, column=1, sticky="ns")
        x_scroll.grid(row=1, column=0, sticky="ew")

        # Gérer les clics sur le tableau
        self.tableau.bind("<Button-1>", self.on_tableau_click)

        entries_frame.grid_rowconfigure(0, weight=1)  # Configure la ligne du tableau pour étendre
        entries_frame.grid_columnconfigure(0, weight=1)  # Configure la colonne du tableau pour étendre

    def create_repartition_frame(self, main_frame):
        # Cadre pour afficher la répartition des contributions
        self.repartition_frame = Frame(main_frame, bg="#f8f9fa", padx=5, pady=5, relief=GROOVE, bd=1)
        self.repartition_frame.grid(row=4, column=0, sticky="ew", pady=(10, 0))

        self.repartition_label = Label(self.repartition_frame, text="", bg="#f8f9fa", font=("Arial", 10), justify=LEFT, wraplength=600)
        self.repartition_label.pack(expand=True, fill=BOTH)

        self.manquants_label = Label(self.repartition_frame, text="", bg="#f8f9fa", font=("Arial", 10), justify=LEFT, fg="red")
        self.manquants_label.pack(expand=True, fill=BOTH, pady=(10, 0))

    def on_tableau_click(self, event):
        # Gestion des clics sur le tableau pour supprimer des contributions
        region = self.tableau.identify("region", event.x, event.y)
        if region != "cell":  # Ne rien faire si le clic n'est pas sur une cellule
            return

        column = self.tableau.identify_column(event.x)  # Identifier la colonne cliquée
        row_id = self.tableau.identify_row(event.y)  # Identifier la ligne cliquée
        if column == '#5':  # Si la colonne d'action est cliquée
            item = self.tableau.item(row_id)  # Récupérer les éléments de la ligne
            prenom, nom, categorie, quantite, _ = item["values"]
            confirm = messagebox.askyesno("Confirmation", f"Supprimer {prenom} {nom} ({categorie}) ?")  # Confirmation avant suppression
            if confirm:
                self.delete_contribution(prenom, nom, categorie, quantite)  # Supprimer la contribution

    def delete_contribution(self, prenom, nom, categorie, quantite):
    # Supprimer une contribution de la base de données
        try:
          self.conn.execute(
            "DELETE FROM contributions WHERE prenom=? AND nom=? AND categorie=? AND quantite=?",
            (prenom, nom, categorie, quantite)
          )
          self.conn.commit()  # Applique les changements
          self.load_data()  # Recharge les données dans le tableau
          messagebox.showinfo("Succès", "Contribution supprimée avec succès")  # Confirmation de suppression
        except Exception as e:
          messagebox.showerror("Erreur", f"Suppression échouée : {str(e)}")  # Affiche une erreur en cas de problème

    def ajouter(self):
        # Ajouter une nouvelle contribution
        if not all([self.nom.get(), self.prenom.get(), self.quantite.get()]):
            messagebox.showwarning("Champs vides", "Veuillez remplir tous les champs.")  # Avertir si les champs sont vides
            return
        try:
            self.conn.execute(
                "INSERT INTO contributions (nom, prenom, categorie, quantite) VALUES (?, ?, ?, ?)",
                (self.nom.get(), self.prenom.get(), self.categorie.get(), self.quantite.get())
            )
            self.conn.commit()  # Applique les changements
            # Réinitialiser les champs après ajout
            self.nom.set("")
            self.prenom.set("")
            self.quantite.set(1)
            self.load_data()  # Recharge les données dans le tableau
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible d'ajouter : {str(e)}")  # Affiche une erreur en cas de problème

    def load_data(self):
        # Charger les données de la base de données dans le tableau
        for item in self.tableau.get_children():  # Supprimer les éléments existants dans le tableau
            self.tableau.delete(item)
        c = self.conn.cursor()  # Crée un curseur pour la base de données
        c.execute("SELECT prenom, nom, categorie, quantite FROM contributions")  # Récupérer les contributions
        rows = c.fetchall()  # Obtenir toutes les lignes
        for row in rows:  # Pour chaque ligne dans les résultats
            self.tableau.insert("", END, values=(row[0], row[1], row[2], row[3], "Supprimer"))  # Insère dans le tableau
        self.update_repartition()  # Met à jour la répartition des contributions

    def update_repartition(self):
        # Mettre à jour l'affichage de répartition en fonction du nombre de participants
        nb = self.nb_participants.get()  # Obtient le nombre de participants
        if nb <= 0:
            self.repartition_label.config(text="Veuillez entrer un nombre de participants valide.")  # Alerte si la valeur est invalide
            return

        # Mettre à jour le nombre de participants dans la configuration
        self.conn.execute("UPDATE configuration SET nb_participants = ? WHERE id=1", (nb,))
        self.conn.commit()  # Applique les changements

        # Récupérer les quantités par catégorie
        c = self.conn.cursor()
        c.execute("SELECT categorie, SUM(quantite) FROM contributions GROUP BY categorie")  # Récupérer la somme des quantités par catégorie
        data = dict(c.fetchall())  # Convertir les résultats en dictionnaire

        lines = []
        missing = []

        # Calculer et afficher l'état de la répartition
        for category in self.categories:
            required = nb  # Nombre requis de participants
            obtained = data.get(category, 0)  # Quantité obtenue pour la catégorie
            lines.append(f"{category.capitalize()}s : {obtained} / {required}")  # Formatter la ligne
            if obtained < required:  # Si quantité obtenue est inférieure à requise
                missing.append(f"{category.capitalize()}s manquants : {required - obtained}")  # Ajouter à la liste des manquants

        # Afficher les résultats sur l'interface
        self.repartition_label.config(text="\n".join(lines))  # Affiche la répartition
        self.manquants_label.config(text="\n".join(missing) if missing else "")  # Affiche les manquants si nécessaire

    def load_images(self):
        # Charge les images des catégories et les affiche
        image_files = ["entree.png", "plat.png", "dessert.png", "boisson.png"]  # Fichiers d'image
        self.photo_images = []  # Liste pour stocker les images chargées
        for i, file in enumerate(image_files):  # Pour chaque image à charger
            try:
                img = Image.open(file)  # Ouvre l'image
                img = img.resize((70, 70), Image.Resampling.LANCZOS)  # Redimensionne l'image
                photo = ImageTk.PhotoImage(img)  # Convertit en format affichable
                if len(self.photo_images) < 4:  # Limite du nombre d'images
                    self.photo_images.append(photo)  # Ajoute à la liste des images
                    # Afficher l'image et la catégorie
                    Label(self.image_frame, image=photo, bg="#fefefe").grid(row=0, column=i, padx=20)
                    Label(self.image_frame, text=self.categories[i].capitalize(), bg="#fefefe", font=("Arial", 10, "bold")).grid(row=1, column=i)
            except FileNotFoundError:
                # Alerte si le fichier image n'existe pas
                Label(self.image_frame, text=f"{self.categories[i]} (image manquante)", bg="#fefefe", fg="red", font=("Arial", 10)).grid(row=0, column=i, padx=10)
            except Exception as ex:
                # Alerte pour toute autre erreur lors du chargement des images
                Label(self.image_frame, text=f"Erreur d'image : {str(ex)}", bg="#fefefe", fg="red", font=("Arial", 10)).grid(row=0, column=i, padx=10)

if __name__ == "__main__":
    try:
        if "DISPLAY" not in os.environ:  # Suppression du problème d'affichage sur certaines configurations
            os.environ['DISPLAY'] = ':0'
        root = Tk()  # Créer la fenêtre principale
        app = RepasApp(root)  # Créer une instance de l'application
        root.mainloop()  # Démarrer la boucle principale de tkinter
    except Exception as e:
        # Affiche une erreur si une exception se produit lors de l'exécution
        print(f"ERREUR: {str(e)}")
        messagebox.showerror("Erreur", f"L'application n'a pas pu démarrer: {str(e)}")