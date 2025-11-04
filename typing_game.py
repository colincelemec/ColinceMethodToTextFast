import tkinter as tk
from tkinter import ttk, messagebox
import json
import time
import random
from datetime import datetime
from typing import List, Dict
import os

# Try to import sound manager
try:
    from sound_effects import get_sound_manager
    SOUND_AVAILABLE = True
except ImportError:
    SOUND_AVAILABLE = False
    print("Sound effects module not found. Running without sound.")

class TypingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("⚡ Speed Typing Master")
        self.root.geometry("900x700")

        # Game state
        self.current_phrase = ""
        self.start_time = None
        self.is_playing = False
        self.difficulty = "medium"
        self.language = "english"
        self.theme = "dark"
        self.mode = "practice"  # practice or challenge
        self.challenge_score = 0
        self.challenge_time_left = 60
        self.phrases_completed = 0

        # Word-by-word tracking
        self.words = []
        self.current_word_index = 0
        self.completed_words = []
        self.total_chars_typed = 0
        self.correct_chars_typed = 0

        # Sound manager
        if SOUND_AVAILABLE:
            self.sound_manager = get_sound_manager()
        else:
            self.sound_manager = None

        # Load data
        self.load_phrases()
        self.load_scores()

        # Setup GUI
        self.setup_theme()
        self.create_widgets()
        self.apply_theme()

    def load_phrases(self):
        """Load phrases from JSON file"""
        try:
            with open('phrases.json', 'r', encoding='utf-8') as f:
                self.phrases = json.load(f)
        except FileNotFoundError:
            messagebox.showerror("Error", "phrases.json file not found!")
            self.root.quit()

    def load_scores(self):
        """Load scores from JSON file"""
        try:
            with open('scores.json', 'r') as f:
                self.scores = json.load(f)
        except FileNotFoundError:
            self.scores = {
                "best_wpm": 0,
                "best_accuracy": 0,
                "total_games": 0,
                "history": []
            }

    def save_scores(self):
        """Save scores to JSON file"""
        with open('scores.json', 'w') as f:
            json.dump(self.scores, f, indent=2)

    def setup_theme(self):
        """Define color themes"""
        self.themes = {
            "dark": {
                "bg": "#1e1e2e",
                "fg": "#cdd6f4",
                "accent": "#89b4fa",
                "success": "#a6e3a1",
                "error": "#f38ba8",
                "secondary": "#313244"
            },
            "light": {
                "bg": "#eff1f5",
                "fg": "#4c4f69",
                "accent": "#1e66f5",
                "success": "#40a02b",
                "error": "#d20f39",
                "secondary": "#ccd0da"
            },
            "neon": {
                "bg": "#0a0e27",
                "fg": "#00ff41",
                "accent": "#ff006e",
                "success": "#00ff41",
                "error": "#ff006e",
                "secondary": "#1a1f3a"
            },
            "retro": {
                "bg": "#2b1b17",
                "fg": "#f4e4c1",
                "accent": "#ff9a3c",
                "success": "#87a330",
                "error": "#d62839",
                "secondary": "#3e2c2a"
            }
        }

    def apply_theme(self):
        """Apply selected theme to all widgets"""
        colors = self.themes[self.theme]
        self.root.configure(bg=colors["bg"])

        # Update all widgets
        self.title_label.configure(bg=colors["bg"], fg=colors["accent"])
        self.phrase_display.configure(
            bg=colors["secondary"],
            fg=colors["fg"],
            insertbackground=colors["accent"]
        )
        self.input_field.configure(
            bg=colors["secondary"],
            fg=colors["fg"],
            insertbackground=colors["accent"]
        )
        self.stats_frame.configure(bg=colors["bg"])
        self.controls_frame.configure(bg=colors["bg"])
        self.menu_frame.configure(bg=colors["bg"])

        for widget in self.stats_frame.winfo_children():
            widget.configure(bg=colors["bg"], fg=colors["fg"])

        # Update text tags for word coloring
        self.phrase_display.tag_config("completed", foreground=colors["success"], font=("Arial", 18, "bold"))
        self.phrase_display.tag_config("current", foreground=colors["accent"], font=("Arial", 18, "bold"), underline=True)
        self.phrase_display.tag_config("pending", foreground=colors["fg"], font=("Arial", 18))

        # Refresh phrase display if game is active
        if self.is_playing and len(self.words) > 0:
            self.update_phrase_display()

    def create_widgets(self):
        """Create all GUI widgets"""
        colors = self.themes[self.theme]

        # Title
        self.title_label = tk.Label(
            self.root,
            text="⚡ SPEED TYPING MASTER ⚡",
            font=("Arial", 28, "bold"),
            bg=colors["bg"],
            fg=colors["accent"]
        )
        self.title_label.pack(pady=20)

        # Menu Frame
        self.menu_frame = tk.Frame(self.root, bg=colors["bg"])
        self.menu_frame.pack(pady=10)

        # Difficulty selection
        tk.Label(
            self.menu_frame,
            text="Difficulty:",
            font=("Arial", 12),
            bg=colors["bg"],
            fg=colors["fg"]
        ).grid(row=0, column=0, padx=5)

        self.difficulty_var = tk.StringVar(value="medium")
        difficulties = ["easy", "medium", "hard"]
        difficulty_menu = ttk.Combobox(
            self.menu_frame,
            textvariable=self.difficulty_var,
            values=difficulties,
            state="readonly",
            width=15
        )
        difficulty_menu.grid(row=0, column=1, padx=5)
        difficulty_menu.bind('<<ComboboxSelected>>', self.on_difficulty_change)

        # Language selection
        tk.Label(
            self.menu_frame,
            text="Language:",
            font=("Arial", 12),
            bg=colors["bg"],
            fg=colors["fg"]
        ).grid(row=0, column=2, padx=5)

        self.language_var = tk.StringVar(value="english")
        languages = ["english", "french"]
        language_menu = ttk.Combobox(
            self.menu_frame,
            textvariable=self.language_var,
            values=languages,
            state="readonly",
            width=15
        )
        language_menu.grid(row=0, column=3, padx=5)
        language_menu.bind('<<ComboboxSelected>>', self.on_language_change)

        # Theme selection
        tk.Label(
            self.menu_frame,
            text="Theme:",
            font=("Arial", 12),
            bg=colors["bg"],
            fg=colors["fg"]
        ).grid(row=0, column=4, padx=5)

        self.theme_var = tk.StringVar(value="dark")
        themes = ["dark", "light", "neon", "retro"]
        theme_menu = ttk.Combobox(
            self.menu_frame,
            textvariable=self.theme_var,
            values=themes,
            state="readonly",
            width=15
        )
        theme_menu.grid(row=0, column=5, padx=5)
        theme_menu.bind('<<ComboboxSelected>>', self.on_theme_change)

        # Mode selection
        tk.Label(
            self.menu_frame,
            text="Mode:",
            font=("Arial", 12),
            bg=colors["bg"],
            fg=colors["fg"]
        ).grid(row=1, column=0, padx=5, pady=10)

        self.mode_var = tk.StringVar(value="practice")
        modes = ["practice", "challenge"]
        mode_menu = ttk.Combobox(
            self.menu_frame,
            textvariable=self.mode_var,
            values=modes,
            state="readonly",
            width=15
        )
        mode_menu.grid(row=1, column=1, padx=5, pady=10)
        mode_menu.bind('<<ComboboxSelected>>', self.on_mode_change)

        # Phrase display
        self.phrase_display = tk.Text(
            self.root,
            font=("Arial", 18),
            height=4,
            width=60,
            wrap=tk.WORD,
            bg=colors["secondary"],
            fg=colors["fg"],
            state=tk.DISABLED,
            relief=tk.FLAT,
            padx=20,
            pady=20
        )
        self.phrase_display.pack(pady=20)

        # Configure text tags for word coloring
        self.phrase_display.tag_config("completed", foreground=colors["success"], font=("Arial", 18, "bold"))
        self.phrase_display.tag_config("current", foreground=colors["accent"], font=("Arial", 18, "bold"), underline=True)
        self.phrase_display.tag_config("pending", foreground=colors["fg"], font=("Arial", 18))

        # Input field
        self.input_field = tk.Text(
            self.root,
            font=("Arial", 16),
            height=4,
            width=60,
            wrap=tk.WORD,
            bg=colors["secondary"],
            fg=colors["fg"],
            insertbackground=colors["accent"],
            relief=tk.FLAT,
            padx=20,
            pady=20
        )
        self.input_field.pack(pady=10)
        self.input_field.bind('<KeyRelease>', self.on_key_press)

        # Stats frame
        self.stats_frame = tk.Frame(self.root, bg=colors["bg"])
        self.stats_frame.pack(pady=20)

        self.time_label = tk.Label(
            self.stats_frame,
            text="Time: 0.0s",
            font=("Arial", 14),
            bg=colors["bg"],
            fg=colors["fg"]
        )
        self.time_label.grid(row=0, column=0, padx=20)

        self.wpm_label = tk.Label(
            self.stats_frame,
            text="WPM: 0",
            font=("Arial", 14),
            bg=colors["bg"],
            fg=colors["fg"]
        )
        self.wpm_label.grid(row=0, column=1, padx=20)

        self.accuracy_label = tk.Label(
            self.stats_frame,
            text="Accuracy: 100%",
            font=("Arial", 14),
            bg=colors["bg"],
            fg=colors["fg"]
        )
        self.accuracy_label.grid(row=0, column=2, padx=20)

        self.score_label = tk.Label(
            self.stats_frame,
            text="Score: 0",
            font=("Arial", 14),
            bg=colors["bg"],
            fg=colors["fg"]
        )
        self.score_label.grid(row=0, column=3, padx=20)

        # Controls frame
        self.controls_frame = tk.Frame(self.root, bg=colors["bg"])
        self.controls_frame.pack(pady=20)

        self.start_button = tk.Button(
            self.controls_frame,
            text="Start Game",
            font=("Arial", 14, "bold"),
            bg=colors["accent"],
            fg=colors["bg"],
            command=self.start_game,
            width=15,
            relief=tk.FLAT,
            cursor="hand2"
        )
        self.start_button.grid(row=0, column=0, padx=10)

        self.new_phrase_button = tk.Button(
            self.controls_frame,
            text="New Phrase",
            font=("Arial", 14),
            bg=colors["secondary"],
            fg=colors["fg"],
            command=self.new_phrase,
            width=15,
            relief=tk.FLAT,
            cursor="hand2",
            state=tk.DISABLED
        )
        self.new_phrase_button.grid(row=0, column=1, padx=10)

        self.leaderboard_button = tk.Button(
            self.controls_frame,
            text="Leaderboard",
            font=("Arial", 14),
            bg=colors["secondary"],
            fg=colors["fg"],
            command=self.show_leaderboard,
            width=15,
            relief=tk.FLAT,
            cursor="hand2"
        )
        self.leaderboard_button.grid(row=0, column=2, padx=10)

        # Best scores display
        self.best_scores_label = tk.Label(
            self.root,
            text=f"🏆 Best WPM: {self.scores['best_wpm']} | Best Accuracy: {self.scores['best_accuracy']}% | Games Played: {self.scores['total_games']}",
            font=("Arial", 11),
            bg=colors["bg"],
            fg=colors["fg"]
        )
        self.best_scores_label.pack(pady=10)

    def on_difficulty_change(self, event):
        """Handle difficulty change"""
        self.difficulty = self.difficulty_var.get()
        if self.is_playing:
            self.new_phrase()

    def on_language_change(self, event):
        """Handle language change"""
        self.language = self.language_var.get()
        if self.is_playing:
            self.new_phrase()

    def on_theme_change(self, event):
        """Handle theme change"""
        self.theme = self.theme_var.get()
        self.apply_theme()

    def on_mode_change(self, event):
        """Handle mode change"""
        self.mode = self.mode_var.get()
        if self.mode == "challenge":
            messagebox.showinfo(
                "Challenge Mode",
                "You have 60 seconds to type as many phrases as possible!\n\nClick 'Start Game' to begin."
            )

    def get_phrase_category(self):
        """Get the appropriate phrase category based on language and difficulty"""
        if self.language == "french":
            if self.difficulty == "easy":
                return "french_easy"
            elif self.difficulty == "medium":
                return "french_medium"
            else:
                # Fall back to medium if hard doesn't exist for French
                return "french_medium"
        else:
            return self.difficulty

    def start_game(self):
        """Start a new game"""
        self.is_playing = True
        self.phrases_completed = 0
        self.challenge_score = 0
        self.input_field.delete('1.0', tk.END)
        self.input_field.config(state=tk.NORMAL)
        self.input_field.focus()
        self.start_button.config(state=tk.DISABLED)
        self.new_phrase_button.config(state=tk.NORMAL)

        if self.mode == "challenge":
            self.challenge_time_left = 60
            self.update_challenge_timer()

        self.new_phrase()

    def new_phrase(self):
        """Load a new phrase"""
        category = self.get_phrase_category()
        if category not in self.phrases:
            messagebox.showerror("Error", f"No phrases found for {category}")
            return

        self.current_phrase = random.choice(self.phrases[category])

        # Initialize word-by-word tracking
        self.words = self.current_phrase.split()
        self.current_word_index = 0
        self.completed_words = []
        self.total_chars_typed = 0
        self.correct_chars_typed = 0

        # Display phrase with highlighting
        self.update_phrase_display()

        self.input_field.delete('1.0', tk.END)
        self.input_field.focus()
        self.start_time = time.time()

        # Reset colors
        colors = self.themes[self.theme]
        self.input_field.config(fg=colors["fg"])

    def update_phrase_display(self):
        """Update phrase display with word-by-word coloring"""
        self.phrase_display.config(state=tk.NORMAL)
        self.phrase_display.delete('1.0', tk.END)

        for i, word in enumerate(self.words):
            if i > 0:
                self.phrase_display.insert(tk.END, " ")

            if i < self.current_word_index:
                # Completed words - green
                self.phrase_display.insert(tk.END, word, "completed")
            elif i == self.current_word_index:
                # Current word - highlighted
                self.phrase_display.insert(tk.END, word, "current")
            else:
                # Pending words - normal
                self.phrase_display.insert(tk.END, word, "pending")

        self.phrase_display.config(state=tk.DISABLED)

    def on_key_press(self, event):
        """Handle key press events - word by word"""
        if not self.is_playing:
            return

        user_input = self.input_field.get('1.0', 'end-1c').strip()
        colors = self.themes[self.theme]

        # Check if we've completed all words
        if self.current_word_index >= len(self.words):
            return

        # Get current word to type
        current_word = self.words[self.current_word_index]

        # Check if input matches current word or is progressing correctly
        if current_word.startswith(user_input):
            self.input_field.config(fg=colors["success"])
            # Play keypress sound for correct typing
            if self.sound_manager:
                self.sound_manager.play_keypress()

            # Check if word is complete (user typed word + space or it's the last word)
            if user_input == current_word:
                # Word completed!
                self.word_completed()
        else:
            self.input_field.config(fg=colors["error"])
            # Play error sound for incorrect typing
            if self.sound_manager and len(user_input) > 0:
                self.sound_manager.play_error()

    def word_completed(self):
        """Handle completion of a single word"""
        colors = self.themes[self.theme]

        # Play success sound for word completion
        if self.sound_manager:
            self.sound_manager.play_success()

        # Track accuracy - word was typed correctly
        completed_word = self.words[self.current_word_index]
        self.correct_chars_typed += len(completed_word)
        self.total_chars_typed += len(completed_word)

        # Add to completed words
        self.completed_words.append(completed_word)
        self.current_word_index += 1

        # Clear input field
        self.input_field.delete('1.0', tk.END)
        self.input_field.config(fg=colors["fg"])

        # Update phrase display with new colors
        self.update_phrase_display()

        # Check if all words are completed
        if self.current_word_index >= len(self.words):
            self.phrase_completed()

    def phrase_completed(self):
        """Handle phrase completion"""
        # Play success sound
        if self.sound_manager:
            self.sound_manager.play_success()

        end_time = time.time()
        time_taken = end_time - self.start_time

        # Calculate stats
        words = len(self.current_phrase.split())
        wpm = int((words / time_taken) * 60)
        accuracy = self.calculate_accuracy()

        # Update display
        self.time_label.config(text=f"Time: {time_taken:.2f}s")
        self.wpm_label.config(text=f"WPM: {wpm}")
        self.accuracy_label.config(text=f"Accuracy: {accuracy}%")

        self.phrases_completed += 1

        if self.mode == "challenge":
            self.challenge_score += wpm
            self.score_label.config(text=f"Score: {self.challenge_score}")
            self.new_phrase()  # Immediately load next phrase
        else:
            # Practice mode - show results
            self.is_playing = False
            self.new_phrase_button.config(state=tk.DISABLED)
            self.start_button.config(state=tk.NORMAL)

            # Save score
            self.save_game_result(wpm, accuracy, time_taken)

            # Show results
            self.show_results(wpm, accuracy, time_taken)

    def update_challenge_timer(self):
        """Update challenge mode timer"""
        if self.mode == "challenge" and self.is_playing:
            if self.challenge_time_left > 0:
                self.challenge_time_left -= 1
                self.time_label.config(text=f"Time Left: {self.challenge_time_left}s")
                self.root.after(1000, self.update_challenge_timer)
            else:
                self.end_challenge()

    def end_challenge(self):
        """End challenge mode"""
        self.is_playing = False
        self.input_field.config(state=tk.DISABLED)
        self.new_phrase_button.config(state=tk.DISABLED)
        self.start_button.config(state=tk.NORMAL)

        avg_wpm = self.challenge_score // self.phrases_completed if self.phrases_completed > 0 else 0

        # Save challenge result
        self.save_game_result(avg_wpm, 100, 60)

        messagebox.showinfo(
            "Challenge Complete!",
            f"Time's up!\n\n"
            f"Phrases completed: {self.phrases_completed}\n"
            f"Total score: {self.challenge_score}\n"
            f"Average WPM: {avg_wpm}\n\n"
            f"Great job!"
        )

    def calculate_accuracy(self):
        """Calculate typing accuracy based on word-by-word tracking"""
        # For word-by-word mode, we assume 100% accuracy since only correct words advance
        # In future, could track mistakes/corrections for more detailed accuracy
        total_chars = len(self.current_phrase)
        if total_chars > 0:
            accuracy = int((self.correct_chars_typed / total_chars) * 100)
        else:
            accuracy = 100
        return accuracy

    def save_game_result(self, wpm, accuracy, time_taken):
        """Save game result to scores"""
        self.scores['total_games'] += 1

        if wpm > self.scores['best_wpm']:
            self.scores['best_wpm'] = wpm

        if accuracy > self.scores['best_accuracy']:
            self.scores['best_accuracy'] = accuracy

        # Add to history
        self.scores['history'].append({
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'wpm': wpm,
            'accuracy': accuracy,
            'time': round(time_taken, 2),
            'difficulty': self.difficulty,
            'language': self.language,
            'mode': self.mode
        })

        # Keep only last 50 games
        if len(self.scores['history']) > 50:
            self.scores['history'] = self.scores['history'][-50:]

        self.save_scores()

        # Update best scores display
        colors = self.themes[self.theme]
        self.best_scores_label.config(
            text=f"🏆 Best WPM: {self.scores['best_wpm']} | Best Accuracy: {self.scores['best_accuracy']}% | Games Played: {self.scores['total_games']}"
        )

    def show_results(self, wpm, accuracy, time_taken):
        """Show results dialog"""
        result_text = f"Phrase completed!\n\n"
        result_text += f"Time: {time_taken:.2f}s\n"
        result_text += f"WPM: {wpm}\n"
        result_text += f"Accuracy: {accuracy}%\n\n"

        if wpm == self.scores['best_wpm']:
            result_text += "🎉 New WPM record!\n"

        if accuracy == self.scores['best_accuracy']:
            result_text += "🎯 New accuracy record!\n"

        messagebox.showinfo("Results", result_text)

    def show_leaderboard(self):
        """Show leaderboard window"""
        leaderboard_window = tk.Toplevel(self.root)
        leaderboard_window.title("🏆 Leaderboard")
        leaderboard_window.geometry("700x500")
        colors = self.themes[self.theme]
        leaderboard_window.configure(bg=colors["bg"])

        # Title
        tk.Label(
            leaderboard_window,
            text="🏆 Your Best Performances",
            font=("Arial", 20, "bold"),
            bg=colors["bg"],
            fg=colors["accent"]
        ).pack(pady=20)

        # Stats summary
        stats_frame = tk.Frame(leaderboard_window, bg=colors["bg"])
        stats_frame.pack(pady=10)

        tk.Label(
            stats_frame,
            text=f"Best WPM: {self.scores['best_wpm']}",
            font=("Arial", 14),
            bg=colors["bg"],
            fg=colors["success"]
        ).grid(row=0, column=0, padx=20)

        tk.Label(
            stats_frame,
            text=f"Best Accuracy: {self.scores['best_accuracy']}%",
            font=("Arial", 14),
            bg=colors["bg"],
            fg=colors["success"]
        ).grid(row=0, column=1, padx=20)

        tk.Label(
            stats_frame,
            text=f"Games Played: {self.scores['total_games']}",
            font=("Arial", 14),
            bg=colors["bg"],
            fg=colors["fg"]
        ).grid(row=0, column=2, padx=20)

        # History
        tk.Label(
            leaderboard_window,
            text="Recent Games:",
            font=("Arial", 14, "bold"),
            bg=colors["bg"],
            fg=colors["fg"]
        ).pack(pady=10)

        # Create scrollable frame for history
        history_frame = tk.Frame(leaderboard_window, bg=colors["bg"])
        history_frame.pack(pady=10, fill=tk.BOTH, expand=True, padx=20)

        canvas = tk.Canvas(history_frame, bg=colors["secondary"])
        scrollbar = tk.Scrollbar(history_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=colors["secondary"])

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Display history (most recent first)
        for i, game in enumerate(reversed(self.scores['history'])):
            game_text = f"{game['date']} | WPM: {game['wpm']} | Accuracy: {game['accuracy']}% | "
            game_text += f"Time: {game['time']}s | {game['difficulty']} | {game['mode']}"

            tk.Label(
                scrollable_frame,
                text=game_text,
                font=("Courier", 10),
                bg=colors["secondary"],
                fg=colors["fg"],
                anchor="w"
            ).pack(fill=tk.X, padx=10, pady=2)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Close button
        tk.Button(
            leaderboard_window,
            text="Close",
            font=("Arial", 12),
            bg=colors["accent"],
            fg=colors["bg"],
            command=leaderboard_window.destroy,
            width=15,
            relief=tk.FLAT,
            cursor="hand2"
        ).pack(pady=20)


def main():
    root = tk.Tk()
    app = TypingGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
