import tkinter as tk
from tkinter import ttk, messagebox
import re
import pymysql
from tkinter.ttk import Combobox
class RatingDialog:
    def __init__(self, parent, series_id, series_name, user_id=None):
        self.top = tk.Toplevel(parent)
        self.top.title(f"Rate {series_name}")
        self.top.geometry("300x200")
        
        self.series_id = series_id
        self.userid = 2
        self.rating_var = tk.StringVar(value="3.0")
        
        frame = ttk.Frame(self.top, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text=f"Rate {series_name}", font=('Helvetica', 12, 'bold')).pack(pady=10)
        
        # Rating scale
        scale_frame = ttk.Frame(frame)
        scale_frame.pack(pady=10)
        
        self.scale = ttk.Scale(scale_frame, from_=1, to=5, orient=tk.HORIZONTAL, 
                             length=200, value=3.0,
                             command=self.update_rating_label)
        self.scale.pack(side=tk.LEFT, padx=5)
        
        self.rating_label = ttk.Label(scale_frame, text="3.0")
        self.rating_label.pack(side=tk.LEFT, padx=5)
        
        # Submit button
        ttk.Button(frame, text="Submit Rating", command=self.submit_rating).pack(pady=20)
    
    def update_rating_label(self, value):
        self.rating_label.config(text=f"{float(value):.1f}")
    
    def submit_rating(self):
        try:
            rating = float(self.scale.get())
            
            conn = pymysql.connect(
                host='localhost',
                user='root',
                password='#',
                database='web_series_recommendation'
            )
            cursor = conn.cursor()
            
            cursor.execute('''INSERT INTO ratings (userid, series_id, ratings) 
                            VALUES (%s, %s, %s)''',
                         (2, self.series_id, rating))
            message = "Rating submitted successfully!"
            
            conn.commit()
            cursor.close()
            conn.close()
            
            messagebox.showinfo("Success", message)
            self.top.destroy()
            
        except pymysql.Error as err:
            messagebox.showerror("Database Error", f"Failed to submit rating: {err}")
            self.top.destroy()

class WebSeriesApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Web Series Recommendation System")
        self.root.geometry("1000x700")
        self.current_user=None;
        
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Database configuration
        self.db_config = {
            'host': 'localhost',
            'user': 'root',
            'password': '#',
            'database': 'web_series_recommendation'
        }
        
        self.show_welcome_page()
        
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_styled_frame(self):
        frame = ttk.Frame(self.root, padding="20")
        frame.place(relx=0.5, rely=0.5, anchor="center")
        return frame
    
    def show_welcome_page(self):
        self.clear_window()
        frame = self.create_styled_frame()
        
        # Title
        title_label = ttk.Label(frame, text="Welcome to Web Series Recommendations", 
                              font=('Helvetica', 24))
        title_label.pack(pady=20)
        
        # Login button
        login_btn = ttk.Button(frame, text="Login", command=self.show_login_page)
        login_btn.pack(pady=10)
        
        # Register button
        register_btn = ttk.Button(frame, text="Register", command=self.show_register_page)
        register_btn.pack(pady=10)
        
        # Skip login button
        skip_btn = ttk.Button(frame, text="Skip Login", 
                            command=lambda: self.show_recommendations())
        skip_btn.pack(pady=10)
    def show_login_page(self):
        """Display the login page"""
        self.clear_window()
        frame = self.create_styled_frame()
        
        title_label = ttk.Label(frame, text="Login", font=('Helvetica', 24))
        title_label.grid(row=0, column=0, columnspan=2, pady=20)
        
        # Email
        ttk.Label(frame, text="Email:").grid(row=1, column=0, pady=5, sticky="e")
        email_var = tk.StringVar()
        email_entry = ttk.Entry(frame, textvariable=email_var, width=30)
        email_entry.grid(row=1, column=1, pady=5)
        
        # Password
        ttk.Label(frame, text="Password:").grid(row=2, column=0, pady=5, sticky="e")
        password_var = tk.StringVar()
        password_entry = ttk.Entry(frame, textvariable=password_var, show="*", width=30)
        password_entry.grid(row=2, column=1, pady=5)
        
        # Login button
        login_btn = ttk.Button(frame, text="Login", 
                             command=lambda: self.login(email_var.get(), password_var.get()))
        login_btn.grid(row=3, column=0, columnspan=2, pady=20)
        
        # Register link
        register_link = ttk.Button(frame, text="Don't have an account? Register", 
                                 command=self.show_register_page)
        register_link.grid(row=4, column=0, columnspan=2)
        
        # Back button
        back_btn = ttk.Button(frame, text="Back", command=self.show_welcome_page)
        back_btn.grid(row=5, column=0, columnspan=2, pady=10)

    def show_register_page(self):
        """Display the registration page"""
        self.clear_window()
        frame = self.create_styled_frame()
        
        # Title
        title_label = ttk.Label(frame, text="Register", font=('Helvetica', 24))
        title_label.grid(row=0, column=0, columnspan=2, pady=20)
        
        # Name
        ttk.Label(frame, text="Name:").grid(row=1, column=0, pady=5, sticky="e")
        name_var = tk.StringVar()
        name_entry = ttk.Entry(frame, textvariable=name_var, width=30)
        name_entry.grid(row=1, column=1, pady=5)
        
        # Email
        ttk.Label(frame, text="Email:").grid(row=2, column=0, pady=5, sticky="e")
        email_var = tk.StringVar()
        email_entry = ttk.Entry(frame, textvariable=email_var, width=30)
        email_entry.grid(row=2, column=1, pady=5)
        
        # Password
        ttk.Label(frame, text="Password:").grid(row=3, column=0, pady=5, sticky="e")
        password_var = tk.StringVar()
        password_entry = ttk.Entry(frame, textvariable=password_var, show="*", width=30)
        password_entry.grid(row=3, column=1, pady=5)
        
        # Register button
        register_btn = ttk.Button(frame, text="Register", 
                                command=lambda: self.register(name_var.get(), 
                                                           email_var.get(), 
                                                           password_var.get()))
        register_btn.grid(row=4, column=0, columnspan=2, pady=20)
        
        # Login link
        login_link = ttk.Button(frame, text="Already have an account? Login", 
                              command=self.show_login_page)
        login_link.grid(row=5, column=0, columnspan=2)
        
        # Back button
        back_btn = ttk.Button(frame, text="Back", command=self.show_welcome_page)
        back_btn.grid(row=6, column=0, columnspan=2, pady=10)
    def add_rating_button(self, series_frame, series, row):
        rate_btn = ttk.Button(
            series_frame,
            text="Rate This Series",
            command=lambda: RatingDialog(
                self.root,
                series['series_id'],
                series['series_name']
            )
        )
        rate_btn.grid(row=row, column=0, sticky="w", pady=5)
    def show_dashboard(self, user_data):
        """Display the dashboard for logged-in users with genre filtering"""
        self.clear_window()
        
        # main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        
        # filter frame
        filter_frame = ttk.Frame(main_frame)
        filter_frame.pack(fill=tk.X, pady=10)
        
        # Genre selection
        ttk.Label(filter_frame, text="Genre:").pack(side=tk.LEFT, padx=5)
        genre_var = tk.StringVar(value="All")
        self.genre_combo = Combobox(filter_frame, textvariable=genre_var, width=20)
        self.load_genres()  # Load genres into combobox
        self.genre_combo.pack(side=tk.LEFT, padx=5)
        
        # Sort selection
        ttk.Label(filter_frame, text="Sort by:").pack(side=tk.LEFT, padx=5)
        sort_var = tk.StringVar(value="rating")
        sort_combo = Combobox(filter_frame, 
                            textvariable=sort_var, 
                            values=["rating", "release_year"],
                            state="readonly",
                            width=15)
        sort_combo.pack(side=tk.LEFT, padx=5)
        
        # frame for recommendations
        recommendations_frame = ttk.Frame(main_frame)
        recommendations_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.show_filtered_recommendations(recommendations_frame, "All", "rating")
        
        self.genre_combo.bind('<<ComboboxSelected>>', 
                            lambda e: self.refresh_filtered_recommendations(
                                recommendations_frame, 
                                genre_var.get(), 
                                sort_var.get()))
        sort_combo.bind('<<ComboboxSelected>>', 
                       lambda e: self.refresh_filtered_recommendations(
                           recommendations_frame, 
                           genre_var.get(), 
                           sort_var.get()))
        
        # Logout button
        logout_btn = ttk.Button(main_frame, text="Logout", command=self.show_welcome_page)
        logout_btn.pack(pady=20)

    def load_genres(self):
        try:
            conn = pymysql.connect(**self.db_config)
            cursor = conn.cursor()
            
            cursor.execute('SELECT genre_name FROM genre ORDER BY genre_name')
            genres = [row[0] for row in cursor.fetchall()]
            
            genres.insert(0, "All")
            self.genre_combo['values'] = genres
            self.genre_combo.current(0)  
            
            cursor.close()
            conn.close()
            
        except pymysql.Error as err:
            messagebox.showerror("Database Error", f"Failed to load genres: {err}")
    def show_filtered_recommendations(self, parent_frame, genre, sort_by):
        """Display recommendations filtered by genre and sorted as specified"""
    # Clear existing recommendations
        for widget in parent_frame.winfo_children():
            widget.destroy()
    
        canvas = tk.Canvas(parent_frame)
        scrollbar = ttk.Scrollbar(parent_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
    
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
    
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
    
        try:
            conn = pymysql.connect(**self.db_config)
            cursor = conn.cursor(pymysql.cursors.DictCursor)
        
            if genre == "All":
                # Query for all series
                if sort_by == "rating":
                    query = '''SELECT DISTINCT ws.series_id, ws.series_name, 
                             ws.release_year, ws.rating, GROUP_CONCAT(g.genre_name) as genres
                             FROM web_series ws 
                             LEFT JOIN series_genre sg ON ws.series_id = sg.series_id
                             LEFT JOIN genre g ON sg.genre_id = g.genre_id
                             GROUP BY ws.series_id, ws.series_name, ws.release_year, ws.rating
                             ORDER BY ws.rating DESC'''
                else:
                    query = '''SELECT DISTINCT ws.series_id, ws.series_name, 
                             ws.release_year, ws.rating, GROUP_CONCAT(g.genre_name) as genres
                             FROM web_series ws 
                             LEFT JOIN series_genre sg ON ws.series_id = sg.series_id
                             LEFT JOIN genre g ON sg.genre_id = g.genre_id
                             GROUP BY ws.series_id, ws.series_name, ws.release_year, ws.rating
                             ORDER BY ws.release_year DESC'''
                cursor.execute(query)
            else:
            # Use direct query instead of stored procedure for both sorting options
                if sort_by == "rating":
                    query = '''SELECT DISTINCT ws.series_id, ws.series_name, 
                             ws.release_year, ws.rating, g.genre_name
                             FROM web_series ws 
                             JOIN series_genre sg ON ws.series_id = sg.series_id
                             JOIN genre g ON sg.genre_id = g.genre_id 
                             WHERE g.genre_name = %s
                             ORDER BY ws.rating DESC'''
                else:
                    query = '''SELECT DISTINCT ws.series_id, ws.series_name, 
                             ws.release_year, ws.rating, g.genre_name
                             FROM web_series ws 
                             JOIN series_genre sg ON ws.series_id = sg.series_id
                             JOIN genre g ON sg.genre_id = g.genre_id 
                             WHERE g.genre_name = %s
                             ORDER BY ws.release_year DESC'''
                cursor.execute(query, (genre,))
        
            series_list = cursor.fetchall()
        
            print(f"Found {len(series_list)} series for genre {genre} sorted by {sort_by}")
        
            for idx, series in enumerate(series_list):
                series_frame = ttk.Frame(scrollable_frame, padding="10")
                series_frame.grid(row=idx, column=0, sticky="ew", pady=5)
            
            # Title and Year
                title_label = ttk.Label(series_frame, 
                                      text=f"{series['series_name']} ({series['release_year']})",
                                      font=('Helvetica', 12, 'bold'))
                title_label.grid(row=0, column=0, sticky="w")
            
            # Rating
                rating_label = ttk.Label(series_frame, 
                                       text=f"Rating: {series['rating']:.1f}")
                rating_label.grid(row=1, column=0, sticky="w")
            
            # Genres (if available)
                if 'genres' in series and series['genres']:
                    genres_label = ttk.Label(series_frame, 
                                           text=f"Genres: {series['genres']}")
                    genres_label.grid(row=2, column=0, sticky="w")
                elif 'genre_name' in series:
                    genres_label = ttk.Label(series_frame, 
                                           text=f"Genre: {series['genre_name']}")
                    genres_label.grid(row=2, column=0, sticky="w")
                self.add_rating_button(series_frame, series, 3)
        
                ttk.Separator(scrollable_frame, orient='horizontal').grid(
                    row=idx+1, column=0, sticky="ew", pady=5)
        
            cursor.close()
            conn.close()
        
        except pymysql.Error as err:
            messagebox.showerror("Database Error", f"Failed to fetch recommendations: {err}")
            print(f"Database Error: {err}")  # Debug print
    
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    def refresh_filtered_recommendations(self, parent_frame, genre, sort_by):
        self.show_filtered_recommendations(parent_frame, genre, sort_by)
    def show_recommendations(self, sort_by="rating"):
        self.clear_window()
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        title_label = ttk.Label(main_frame, 
                              text="Web Series Recommendations", 
                              font=('Helvetica', 24))
        title_label.pack(pady=20)
        
        self.show_recommendations_in_frame(main_frame, sort_by)
        
        # Back button
        back_btn = ttk.Button(main_frame, text="Back to Welcome Page", 
                            command=self.show_welcome_page)
        back_btn.pack(pady=20)

    def show_recommendations_in_frame(self, parent_frame, sort_by="rating"):
        
        sort_frame = ttk.Frame(parent_frame)
        sort_frame.pack(fill=tk.X, pady=10)
    
        ttk.Label(sort_frame, text="Sort by:").pack(side=tk.LEFT, padx=5)
        sort_var = tk.StringVar(value=sort_by)
        sort_combo = Combobox(sort_frame, 
                            textvariable=sort_var, 
                            values=["rating", "release_year"],  # Updated to match schema
                            state="readonly",
                            width=15)
        sort_combo.pack(side=tk.LEFT, padx=5)
    
        canvas = tk.Canvas(parent_frame)
        scrollbar = ttk.Scrollbar(parent_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
    
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
    
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
    
        try:
            conn = pymysql.connect(**self.db_config)
            cursor = conn.cursor(pymysql.cursors.DictCursor)
        
            if sort_by == "rating":
                query = 'SELECT series_id, series_name, release_year, rating FROM web_series ORDER BY rating DESC'
            else:
                query = 'SELECT series_id, series_name, release_year, rating FROM web_series ORDER BY release_year DESC'
            
            cursor.execute(query)
            series_list = cursor.fetchall()
        
            for idx, series in enumerate(series_list):
                series_frame = ttk.Frame(scrollable_frame, padding="10")
                series_frame.grid(row=idx, column=0, sticky="ew", pady=5)
            
                title_label = ttk.Label(series_frame, 
                                      text=f"{series['series_name']} ({series['release_year']})",
                                      font=('Helvetica', 12, 'bold'))
                title_label.grid(row=0, column=0, sticky="w")
            
                rating_label = ttk.Label(series_frame, 
                                       text=f"Rating: {series['rating']:.1f}")  # Format to 1 decimal place
                rating_label.grid(row=1, column=0, sticky="w")
            
                ttk.Separator(scrollable_frame, orient='horizontal').grid(
                    row=idx+1, column=0, sticky="ew", pady=5)
        
            cursor.close()
            conn.close()
        
        except pymysql.Error as err:
            messagebox.showerror("Database Error", f"Failed to fetch recommendations: {err}")
    
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
        sort_combo.bind('<<ComboboxSelected>>', 
                   lambda e: self.refresh_recommendations(sort_var.get()))
    def refresh_recommendations(self, sort_by):
        self.clear_window()
        self.show_recommendations(sort_by)

    def validate_email(self, email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def login(self, email, password):
        if not email or not password:
            messagebox.showerror("Error", "Please fill in all fields")
            return
            
        try:
            conn = pymysql.connect(**self.db_config)
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            
            cursor.execute('SELECT * FROM user WHERE email = %s', (email,))
            user = cursor.fetchone()
            
            if user and user['Password'] == password:
                messagebox.showinfo("Success", "Login successful!")
                self.show_dashboard(user)
            else:
                messagebox.showerror("Error", "Invalid email or password")
                
            cursor.close()
            conn.close()
            
        except pymysql.Error as err:
            messagebox.showerror("Database Error", f"Login failed: {err}")

    def register(self, name, email, password):
        if not name or not email or not password:
            messagebox.showerror("Error", "Please fill in all fields")
            return
            
        if not self.validate_email(email):
            messagebox.showerror("Error", "Invalid email format")
            return
            
        try:
            conn = pymysql.connect(**self.db_config)
            cursor = conn.cursor()
            
            cursor.execute(
                'INSERT INTO user (userName, email, password) VALUES (%s, %s, %s)',
                (name, email, password)
            )
            
            conn.commit()
            cursor.close()
            conn.close()
            
            messagebox.showinfo("Success", "Registration successful!")
            self.show_login_page()
            
        except pymysql.IntegrityError:
            messagebox.showerror("Error", "Email already exists")
        except pymysql.Error as err:
            messagebox.showerror("Database Error", f"Registration failed: {err}")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = WebSeriesApp()
    app.run()