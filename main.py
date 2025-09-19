import sys
import numpy as np
import matplotlib
matplotlib.use('Qt5Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.patches as patches

from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QTabWidget, QLabel, QPushButton, 
                            QSlider, QSpinBox, QComboBox, QTextEdit, QSplitter,
                            QGroupBox, QGridLayout, QFrame, QScrollArea)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QFont, QPalette, QColor, QIcon

class Colors:
    PRIMARY = "#0f172a"      # Azul marino oscuro
    SECONDARY = "#1e293b"    # Gris azulado
    ACCENT = "#3b82f6"       # Azul brillante
    SUCCESS = "#10b981"      # Verde esmeralda
    WARNING = "#f59e0b"      # Naranja
    DANGER = "#ef4444"       # Rojo
    BACKGROUND = "#f8fafc"   # Gris muy claro
    CARD = "#ffffff"         # Blanco puro
    FOREGROUND = "#1e293b"   # Texto principal
    MUTED = "#64748b"        # Texto secundario
    BORDER = "#e2e8f0"       # Bordes sutiles
    CODE_BG = "#0f172a"      # Fondo para código
    CODE_TEXT = "#e2e8f0"    # Texto de código

class ModernButton(QPushButton):
    def __init__(self, text, primary=False, danger=False):
        super().__init__(text)
        self.primary = primary
        self.danger = danger
        self.setStyleSheet(self.get_style())
        self.setMinimumHeight(42)
        self.setFont(QFont("Segoe UI", 10, QFont.Bold))
        
    def get_style(self):
        if self.danger:
            return f"""
                QPushButton {{
                    background-color: {Colors.DANGER};
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 10px 20px;
                    font-weight: bold;
                }}
                QPushButton:hover {{
                    background-color: #dc2626;
                    transform: translateY(-1px);
                }}
                QPushButton:pressed {{
                    background-color: #b91c1c;
                }}
            """
        elif self.primary:
            return f"""
                QPushButton {{
                    background-color: {Colors.ACCENT};
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 10px 20px;
                    font-weight: bold;
                    box-shadow: 0 2px 4px rgba(59, 130, 246, 0.3);
                }}
                QPushButton:hover {{
                    background-color: #2563eb;
                    transform: translateY(-1px);
                    box-shadow: 0 4px 8px rgba(59, 130, 246, 0.4);
                }}
                QPushButton:pressed {{
                    background-color: #1d4ed8;
                }}
            """
        else:
            return f"""
                QPushButton {{
                    background-color: {Colors.CARD};
                    color: {Colors.FOREGROUND};
                    border: 2px solid {Colors.BORDER};
                    border-radius: 8px;
                    padding: 10px 20px;
                    font-weight: 600;
                }}
                QPushButton:hover {{
                    background-color: {Colors.BACKGROUND};
                    border-color: {Colors.ACCENT};
                    color: {Colors.ACCENT};
                }}
            """

class ModernCard(QFrame):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.CARD};
                border-radius: 12px;
                border: 1px solid {Colors.BORDER};
                padding: 20px;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
            }}
        """)

class FractalCanvas(FigureCanvas):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        super().__init__(self.fig)
        self.setParent(parent)
        
        # Configurar estilo matplotlib
        plt.style.use('default')
        self.fig.patch.set_facecolor(Colors.BACKGROUND)
        
        self.axes = self.fig.add_subplot(111)
        self.axes.set_facecolor(Colors.BACKGROUND)
        
    def plot_mandelbrot(self, width=800, height=600, max_iter=100):
        """Genera y visualiza el conjunto de Mandelbrot"""
        self.axes.clear()
        
        # Crear grid de números complejos
        x = np.linspace(-2.5, 1.5, width)
        y = np.linspace(-1.5, 1.5, height)
        X, Y = np.meshgrid(x, y)
        C = X + 1j*Y
        
        # Calcular conjunto de Mandelbrot
        Z = np.zeros_like(C)
        M = np.zeros(C.shape)
        
        for i in range(max_iter):
            mask = np.abs(Z) <= 2
            Z[mask] = Z[mask]**2 + C[mask]
            M[~mask & (M == 0)] = i
            
        M[M == 0] = max_iter
        
        # Visualizar con colores atractivos
        im = self.axes.imshow(M, extent=[-2.5, 1.5, -1.5, 1.5], 
                             cmap='viridis', origin='lower')
        self.axes.set_title('Conjunto de Mandelbrot', 
                           fontsize=14, fontweight='bold', color=Colors.FOREGROUND)
        self.axes.set_xlabel('Re(c)', color=Colors.FOREGROUND)
        self.axes.set_ylabel('Im(c)', color=Colors.FOREGROUND)
        
        # Colorbar
        cbar = self.fig.colorbar(im, ax=self.axes)
        cbar.set_label('Iteraciones', color=Colors.FOREGROUND)
        
        self.draw()
        
    def plot_julia(self, c_real=-0.7, c_imag=0.27015, width=800, height=600, max_iter=100):
        """Genera y visualiza el conjunto de Julia"""
        self.axes.clear()
        
        # Crear grid
        x = np.linspace(-2, 2, width)
        y = np.linspace(-2, 2, height)
        X, Y = np.meshgrid(x, y)
        Z = X + 1j*Y
        
        # Parámetro complejo para Julia
        c = complex(c_real, c_imag)
        
        # Calcular conjunto de Julia
        M = np.zeros(Z.shape)
        
        for i in range(max_iter):
            mask = np.abs(Z) <= 2
            Z[mask] = Z[mask]**2 + c
            M[~mask & (M == 0)] = i
            
        M[M == 0] = max_iter
        
        # Visualizar
        im = self.axes.imshow(M, extent=[-2, 2, -2, 2], 
                             cmap='plasma', origin='lower')
        self.axes.set_title(f'Conjunto de Julia (c = {c:.3f})', 
                           fontsize=14, fontweight='bold', color=Colors.FOREGROUND)
        self.axes.set_xlabel('Re(z)', color=Colors.FOREGROUND)
        self.axes.set_ylabel('Im(z)', color=Colors.FOREGROUND)
        
        # Colorbar
        cbar = self.fig.colorbar(im, ax=self.axes)
        cbar.set_label('Iteraciones', color=Colors.FOREGROUND)
        
        self.draw()

class AutomataVisualizer(QWidget):
    def __init__(self):
        super().__init__()
        self.current_state = 'q0'
        self.input_string_text = ""
        self.current_position = 0
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        title_layout = QHBoxLayout()
        title = QLabel("🔄 Simulador de Autómatas Finitos Deterministas")
        title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title.setStyleSheet(f"color: {Colors.PRIMARY}; margin: 15px 0;")
        title_layout.addWidget(title)
        title_layout.addStretch()
        
        # Estado actual prominente
        self.state_indicator = QLabel(f"Estado: {self.current_state}")
        self.state_indicator.setFont(QFont("Consolas", 12, QFont.Bold))
        self.state_indicator.setStyleSheet(f"""
            QLabel {{
                background-color: {Colors.CODE_BG};
                color: {Colors.CODE_TEXT};
                border-radius: 6px;
                padding: 8px 16px;
                border: 2px solid {Colors.ACCENT};
            }}
        """)
        title_layout.addWidget(self.state_indicator)
        
        layout.addLayout(title_layout)
        
        canvas_card = ModernCard()
        canvas_layout = QVBoxLayout(canvas_card)
        
        # Canvas más grande para mejor visualización
        self.automata_canvas = FigureCanvas(Figure(figsize=(14, 10), facecolor=Colors.CODE_BG))
        self.automata_canvas.figure.patch.set_facecolor(Colors.CODE_BG)
        # Establecer tamaño mínimo para asegurar visibilidad completa
        self.automata_canvas.setMinimumHeight(600)
        self.automata_canvas.setMinimumWidth(800)
        canvas_layout.addWidget(self.automata_canvas)
        
        layout.addWidget(canvas_card)
        
        controls_card = ModernCard()
        controls_layout = QGridLayout(controls_card)
        controls_card.setMaximumHeight(180)  # Limitar altura de controles
        
        # Selector de autómata predefinido
        controls_layout.addWidget(QLabel("Autómata:"), 0, 0)
        self.automata_selector = QComboBox()
        self.automata_selector.addItems([
            "Números pares de 1s", 
            "Divisible por 3", 
            "Contiene '101'",
            "Empieza y termina con 1"
        ])
        self.automata_selector.setStyleSheet(f"""
            QComboBox {{
                border: 2px solid {Colors.BORDER};
                border-radius: 8px;
                padding: 8px 12px;
                background-color: {Colors.CARD};
                font-family: 'Consolas';
                font-size: 11px;
            }}
            QComboBox:focus {{
                border-color: {Colors.ACCENT};
            }}
        """)
        self.automata_selector.currentTextChanged.connect(self.load_automata)
        controls_layout.addWidget(self.automata_selector, 0, 1, 1, 2)
        
        # Input string con estilo de terminal
        controls_layout.addWidget(QLabel("Cadena de entrada:"), 1, 0)
        self.input_string = QTextEdit()
        self.input_string.setMaximumHeight(50)  # Más compacto
        self.input_string.setPlainText("1101")
        self.input_string.setStyleSheet(f"""
            QTextEdit {{
                border: 2px solid {Colors.BORDER};
                border-radius: 8px;
                padding: 8px;
                background-color: {Colors.CODE_BG};
                color: {Colors.CODE_TEXT};
                font-family: 'Consolas';
                font-size: 12px;
                font-weight: bold;
            }}
            QTextEdit:focus {{
                border-color: {Colors.ACCENT};
            }}
        """)
        controls_layout.addWidget(self.input_string, 1, 1, 1, 2)
        
        simulate_btn = ModernButton("▶ Simular Completo", primary=True)
        simulate_btn.clicked.connect(self.simulate_automata)
        controls_layout.addWidget(simulate_btn, 2, 0)
        
        step_btn = ModernButton("⏭ Paso a Paso")
        step_btn.clicked.connect(self.step_simulation)
        controls_layout.addWidget(step_btn, 2, 1)
        
        reset_btn = ModernButton("🔄 Reiniciar", danger=True)
        reset_btn.clicked.connect(self.reset_simulation)
        controls_layout.addWidget(reset_btn, 2, 2)
        
        layout.addWidget(controls_card)
        
        info_card = ModernCard()
        info_layout = QVBoxLayout(info_card)
        info_card.setMaximumHeight(150)  # Limitar altura
        
        info_title = QLabel("📋 Información del Autómata")
        info_title.setFont(QFont("Segoe UI", 12, QFont.Bold))
        info_title.setStyleSheet(f"color: {Colors.PRIMARY};")
        info_layout.addWidget(info_title)
        
        self.automata_info = QLabel()
        self.automata_info.setStyleSheet(f"""
            QLabel {{
                background-color: {Colors.BACKGROUND};
                border-radius: 6px;
                padding: 8px;
                color: {Colors.FOREGROUND};
                font-family: 'Consolas';
                font-size: 9px;
            }}
        """)
        info_layout.addWidget(self.automata_info)
        
        layout.addWidget(info_card)
        
        self.setLayout(layout)
        
        # Cargar autómata inicial
        self.load_automata()

    def load_automata(self):
        """Carga el autómata seleccionado"""
        automata_type = self.automata_selector.currentText()
        
        if automata_type == "Números pares de 1s":
            self.states = ['q0', 'q1']
            self.initial_state = 'q0'
            self.final_states = ['q0']
            self.transitions = {
                ('q0', '0'): 'q0',
                ('q0', '1'): 'q1',
                ('q1', '0'): 'q1',
                ('q1', '1'): 'q0'
            }
            self.description = "Acepta cadenas con número par de 1s\nEstados: q0 (par), q1 (impar)\nEstado inicial: q0 (⭐)\nEstados finales: q0 (✓)"
            
        elif automata_type == "Divisible por 3":
            self.states = ['q0', 'q1', 'q2']
            self.initial_state = 'q0'
            self.final_states = ['q0']
            self.transitions = {
                ('q0', '0'): 'q0',
                ('q0', '1'): 'q1',
                ('q1', '0'): 'q2',
                ('q1', '1'): 'q0',
                ('q2', '0'): 'q1',
                ('q2', '1'): 'q2'
            }
            self.description = "Acepta números binarios divisibles por 3\nEstados: q0 (resto 0), q1 (resto 1), q2 (resto 2)\nEstado inicial: q0 (⭐)\nEstados finales: q0 (✓)"
            
        self.automata_info.setText(self.description)
        self.reset_simulation()
        self.draw_automata()
        
    def draw_automata(self):
        """Dibuja el autómata con estados inicial y final claramente marcados"""
        ax = self.automata_canvas.figure.clear()
        ax = self.automata_canvas.figure.add_subplot(111)
        ax.set_facecolor('#0a0e1a')  # Fondo más oscuro y profesional
        
        if len(self.states) == 2:
            positions = {
                'q0': (3, 4),
                'q1': (7, 4)
            }
        else:  # 3 estados - disposición triangular más estética y espaciada
            positions = {
                'q0': (5, 6),
                'q1': (2, 2),
                'q2': (8, 2)
            }
        
        drawn_transitions = set()
        for (from_state, symbol), to_state in self.transitions.items():
            if (from_state, to_state) in drawn_transitions:
                continue
                
            from_pos = positions[from_state]
            to_pos = positions[to_state]
            
            # Calcular símbolos para esta transición
            symbols = []
            for (fs, sym), ts in self.transitions.items():
                if fs == from_state and ts == to_state:
                    symbols.append(sym)
            
            if from_state == to_state:
                loop_center = (from_pos[0], from_pos[1] + 1.2)
                loop = patches.Arc(loop_center, 1.0, 1.0, angle=0, 
                                 theta1=30, theta2=330, linewidth=4, 
                                 color='#60a5fa', zorder=2)
                ax.add_patch(loop)
                
                # Flecha para el loop más visible
                ax.arrow(from_pos[0] + 0.4, from_pos[1] + 1.0, 0.1, -0.2,
                        head_width=0.15, head_length=0.15, 
                        fc='#60a5fa', ec='#60a5fa', linewidth=3, zorder=3)
                
                ax.text(from_pos[0], from_pos[1] + 1.8, ','.join(symbols),
                       ha='center', va='center', fontweight='bold',
                       color='white', fontsize=14,
                       bbox=dict(boxstyle="round,pad=0.5", facecolor='#1e40af', 
                               edgecolor='#60a5fa', linewidth=2, alpha=0.9),
                       zorder=4)
            else:
                dx = to_pos[0] - from_pos[0]
                dy = to_pos[1] - from_pos[1]
                length = np.sqrt(dx**2 + dy**2)
                
                # Puntos de inicio y fin (en el borde de los círculos)
                start_x = from_pos[0] + 0.6 * dx / length
                start_y = from_pos[1] + 0.6 * dy / length
                end_x = to_pos[0] - 0.6 * dx / length
                end_y = to_pos[1] - 0.6 * dy / length
                
                ax.arrow(start_x, start_y, end_x - start_x, end_y - start_y,
                        head_width=0.2, head_length=0.25, 
                        fc='#60a5fa', ec='#60a5fa', 
                        linewidth=4, zorder=2)
                
                mid_x = (start_x + end_x) / 2
                mid_y = (start_y + end_y) / 2
                
                # Offset para evitar superposición con la flecha
                offset_y = 0.4 if dy >= 0 else -0.4
                
                ax.text(mid_x, mid_y + offset_y, ','.join(symbols),
                       ha='center', va='center', fontweight='bold',
                       color='white', fontsize=14,
                       bbox=dict(boxstyle="round,pad=0.5", facecolor='#1e40af', 
                               edgecolor='#60a5fa', linewidth=2, alpha=0.9),
                       zorder=4)
            
            drawn_transitions.add((from_state, to_state))
        
        for state in self.states:
            pos = positions[state]
            
            if state == self.current_state:
                color = '#f59e0b'  # Amarillo/naranja para estado actual
                edge_color = '#d97706'
                edge_width = 5
                text_color = 'white'
            elif state in self.final_states:
                color = '#10b981'  # Verde para estados finales
                edge_color = '#059669'
                edge_width = 4
                text_color = 'white'
            else:
                color = '#3b82f6'   # Azul para estados normales
                edge_color = '#2563eb'
                edge_width = 4
                text_color = 'white'
            
            # Sombra más pronunciada
            shadow = plt.Circle((pos[0]+0.08, pos[1]-0.08), 0.6, 
                              color='black', alpha=0.4, zorder=3)
            ax.add_patch(shadow)
            
            # Círculo principal del estado más grande
            circle = plt.Circle(pos, 0.6, color=color, alpha=0.95, 
                              edgecolor=edge_color, linewidth=edge_width, zorder=4)
            ax.add_patch(circle)
            
            if state in self.final_states:
                outer_circle = plt.Circle(pos, 0.75, fill=False, 
                                        edgecolor='#10b981', linewidth=5, zorder=5)
                ax.add_patch(outer_circle)
                # Marca de check para estados finales más grande
                ax.text(pos[0]+0.9, pos[1]+0.7, '✓', fontsize=24, 
                       color='#10b981', fontweight='bold', zorder=6,
                       bbox=dict(boxstyle="circle,pad=0.15", facecolor='white', alpha=0.95))
            
            if state == self.initial_state:
                # Flecha más larga y gruesa
                ax.arrow(pos[0]-1.5, pos[1], 0.8, 0, head_width=0.2, head_length=0.25,
                        fc='#f59e0b', ec='#d97706', linewidth=5, zorder=5)
                # Estrella para marcar inicio
                ax.text(pos[0]-2.0, pos[1], '⭐', fontsize=22, 
                       color='#f59e0b', fontweight='bold', ha='center', zorder=6)
                ax.text(pos[0]-2.0, pos[1]-0.5, 'INICIO', fontsize=12, 
                       color='#f59e0b', fontweight='bold', ha='center', zorder=6)
            
            ax.text(pos[0], pos[1], state, ha='center', va='center', 
                   fontweight='bold', color=text_color, fontsize=18, zorder=6)
        
        ax.set_xlim(-1, 11)
        ax.set_ylim(0, 8)
        ax.set_aspect('equal')
        
        ax.set_title('AUTÓMATA FINITO DETERMINISTA', 
                    fontweight='bold', color='white', fontsize=22, pad=30)
        ax.axis('off')
        
        legend_elements = [
            "⭐ Estado Inicial",
            "🔵 Estado Normal", 
            "🟢 Estado Final",
            "🟡 Estado Actual",
            "✓ Aceptación"
        ]
        legend_text = "    ".join(legend_elements)
        ax.text(5.5, 0.5, legend_text, ha='center', va='center',
               color='white', fontsize=13, fontweight='bold',
               bbox=dict(boxstyle="round,pad=0.8", facecolor='#1e293b', 
                       edgecolor='#60a5fa', linewidth=3, alpha=0.95))
        
        info_text = f"Estados: {len(self.states)} | Transiciones: {len(self.transitions)}"
        ax.text(10.2, 7.5, info_text, ha='right', va='top',
               color='#94a3b8', fontsize=11, fontweight='bold',
               bbox=dict(boxstyle="round,pad=0.4", facecolor='#0f172a', alpha=0.8))
        
        self.automata_canvas.draw()

    def simulate_automata(self):
        """Simula el autómata completo"""
        input_text = self.input_string.toPlainText().strip()
        if not input_text:
            return
            
        self.current_state = self.initial_state
        self.current_position = 0
        
        for i, symbol in enumerate(input_text):
            if (self.current_state, symbol) in self.transitions:
                self.current_state = self.transitions[(self.current_state, symbol)]
            else:
                # Transición no definida - rechazar
                self.current_state = "REJECT"
                break
                
        # Actualizar indicador de estado
        if self.current_state in self.final_states:
            result = "ACEPTADA ✓"
            color = Colors.SUCCESS
        elif self.current_state == "REJECT":
            result = "RECHAZADA ✗"
            color = Colors.DANGER
        else:
            result = "RECHAZADA ✗"
            color = Colors.DANGER
            
        self.state_indicator.setText(f"Estado: {self.current_state} | Cadena: {result}")
        self.state_indicator.setStyleSheet(f"""
            QLabel {{
                background-color: {color};
                color: white;
                border-radius: 6px;
                padding: 8px 16px;
                border: 2px solid {color};
                font-weight: bold;
            }}
        """)
        
        self.draw_automata()
        
    def step_simulation(self):
        """Ejecuta un paso de la simulación"""
        input_text = self.input_string.toPlainText().strip()
        if self.current_position >= len(input_text):
            return
            
        symbol = input_text[self.current_position]
        if (self.current_state, symbol) in self.transitions:
            self.current_state = self.transitions[(self.current_state, symbol)]
            self.current_position += 1
        else:
            self.current_state = "REJECT"
            
        self.state_indicator.setText(f"Estado: {self.current_state} | Posición: {self.current_position}")
        self.draw_automata()
        
    def reset_simulation(self):
        """Reinicia la simulación"""
        self.current_state = self.initial_state
        self.current_position = 0
        self.state_indicator.setText(f"Estado: {self.current_state}")
        self.state_indicator.setStyleSheet(f"""
            QLabel {{
                background-color: {Colors.CODE_BG};
                color: {Colors.CODE_TEXT};
                border-radius: 6px;
                padding: 8px 16px;
                border: 2px solid {Colors.ACCENT};
            }}
        """)
        self.draw_automata()

class TuringMachineVisualizer(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Título
        title = QLabel("⚙️ Simulador de Máquina de Turing")
        title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title.setStyleSheet(f"color: {Colors.PRIMARY}; margin: 10px;")
        layout.addWidget(title)
        
        # Visualización de la cinta
        tape_card = ModernCard()
        tape_layout = QVBoxLayout(tape_card)
        
        tape_label = QLabel("Cinta de la Máquina de Turing:")
        tape_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        tape_layout.addWidget(tape_label)
        
        # Simulación visual de la cinta
        self.tape_display = QLabel("□ □ □ 1 0 1 1 □ □ □")
        self.tape_display.setFont(QFont("Courier", 14))
        self.tape_display.setStyleSheet(f"""
            QLabel {{
                background-color: white;
                border: 2px solid {Colors.PRIMARY};
                border-radius: 8px;
                padding: 15px;
                text-align: center;
            }}
        """)
        tape_layout.addWidget(self.tape_display)
        
        # Indicador de cabezal
        head_label = QLabel("↑ Cabezal")
        head_label.setAlignment(Qt.AlignCenter)
        head_label.setStyleSheet(f"color: {Colors.PRIMARY}; font-weight: bold;")
        tape_layout.addWidget(head_label)
        
        layout.addWidget(tape_card)
        
        # Controles
        controls_card = ModernCard()
        controls_layout = QGridLayout(controls_card)
        
        # Estado actual
        controls_layout.addWidget(QLabel("Estado actual:"), 0, 0)
        self.current_state = QLabel("q0")
        self.current_state.setStyleSheet(f"""
            QLabel {{
                background-color: {Colors.PRIMARY};
                color: white;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }}
        """)
        controls_layout.addWidget(self.current_state, 0, 1)
        
        # Botones de control
        step_btn = ModernButton("Ejecutar Paso", primary=True)
        controls_layout.addWidget(step_btn, 1, 0)
        
        run_btn = ModernButton("Ejecutar Todo")
        controls_layout.addWidget(run_btn, 1, 1)
        
        reset_btn = ModernButton("Reiniciar")
        controls_layout.addWidget(reset_btn, 1, 2)
        
        layout.addWidget(controls_card)
        self.setLayout(layout)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("🔬 Visualizador Avanzado de Fractales y Teoría de la Computación")
        self.setGeometry(100, 100, 1600, 1000)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QHBoxLayout(central_widget)
        
        # Splitter para dividir la interfaz
        splitter = QSplitter(Qt.Horizontal)
        
        # Panel izquierdo - Controles
        left_panel = self.create_control_panel()
        splitter.addWidget(left_panel)
        
        # Panel derecho - Visualizaciones
        right_panel = self.create_visualization_panel()
        splitter.addWidget(right_panel)
        
        # Configurar proporciones
        splitter.setSizes([450, 1150])
        main_layout.addWidget(splitter)
        
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: {Colors.BACKGROUND};
            }}
            QLabel {{
                color: {Colors.FOREGROUND};
            }}
            QGroupBox {{
                font-weight: bold;
                border: 2px solid {Colors.BORDER};
                border-radius: 8px;
                margin-top: 1ex;
                padding-top: 10px;
                background-color: {Colors.CARD};
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 8px 0 8px;
                color: {Colors.PRIMARY};
                font-size: 12px;
            }}
        """)

    def create_control_panel(self):
        """Crea el panel de controles izquierdo"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        
        # Título del panel
        title = QLabel("Panel de Control")
        title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title.setStyleSheet(f"color: {Colors.PRIMARY}; margin: 15px 0;")
        layout.addWidget(title)
        
        # Sección Fractales
        fractals_group = QGroupBox("Parámetros de Fractales")
        fractals_group.setFont(QFont("Segoe UI", 12, QFont.Bold))
        fractals_layout = QVBoxLayout(fractals_group)
        
        # Tipo de fractal
        fractals_layout.addWidget(QLabel("Tipo de Fractal:"))
        self.fractal_type = QComboBox()
        self.fractal_type.addItems(["Mandelbrot", "Julia", "Sierpinski"])
        self.fractal_type.setStyleSheet(f"""
            QComboBox {{
                border: 2px solid {Colors.BORDER};
                border-radius: 8px;
                padding: 8px 12px;
                background-color: {Colors.CARD};
                font-family: 'Consolas';
                font-size: 11px;
            }}
            QComboBox:focus {{
                border-color: {Colors.ACCENT};
            }}
        """)
        fractals_layout.addWidget(self.fractal_type)
        
        # Iteraciones
        fractals_layout.addWidget(QLabel("Iteraciones:"))
        self.iterations_slider = QSlider(Qt.Horizontal)
        self.iterations_slider.setRange(50, 500)
        self.iterations_slider.setValue(100)
        self.iterations_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{
                border: 1px solid {Colors.BORDER};
                height: 8px;
                background: {Colors.CARD};
                border-radius: 4px;
            }}
            QSlider::handle:horizontal {{
                background: {Colors.PRIMARY};
                border: 1px solid {Colors.PRIMARY};
                width: 18px;
                margin: -5px 0;
                border-radius: 9px;
            }}
        """)
        fractals_layout.addWidget(self.iterations_slider)
        
        self.iterations_label = QLabel("100")
        self.iterations_label.setAlignment(Qt.AlignCenter)
        fractals_layout.addWidget(self.iterations_label)
        
        # Conectar slider con label
        self.iterations_slider.valueChanged.connect(
            lambda v: self.iterations_label.setText(str(v))
        )
        
        # Parámetros Julia (solo para Julia)
        fractals_layout.addWidget(QLabel("Parámetro Real (Julia):"))
        self.julia_real = QSlider(Qt.Horizontal)
        self.julia_real.setRange(-200, 100)
        self.julia_real.setValue(-70)
        self.julia_real.setStyleSheet(self.iterations_slider.styleSheet())
        fractals_layout.addWidget(self.julia_real)
        
        fractals_layout.addWidget(QLabel("Parámetro Imaginario (Julia):"))
        self.julia_imag = QSlider(Qt.Horizontal)
        self.julia_imag.setRange(-100, 100)
        self.julia_imag.setValue(27)
        self.julia_imag.setStyleSheet(self.iterations_slider.styleSheet())
        fractals_layout.addWidget(self.julia_imag)
        
        # Botón generar
        generate_btn = ModernButton("Generar Fractal", primary=True)
        generate_btn.clicked.connect(self.generate_fractal)
        fractals_layout.addWidget(generate_btn)
        
        layout.addWidget(fractals_group)
        
        # Sección Información
        info_group = QGroupBox("Información")
        info_group.setFont(QFont("Segoe UI", 12, QFont.Bold))
        info_layout = QVBoxLayout(info_group)
        
        self.info_text = QTextEdit()
        self.info_text.setMaximumHeight(150)
        self.info_text.setStyleSheet(f"""
            QTextEdit {{
                border: 1px solid {Colors.BORDER};
                border-radius: 6px;
                padding: 8px;
                background-color: white;
            }}
        """)
        self.info_text.setPlainText(
            "Los fractales son estructuras geométricas que exhiben "
            "autosimilitud a diferentes escalas. En este visualizador "
            "puedes explorar diferentes tipos de fractales y entender "
            "su relación con los autómatas y máquinas de Turing."
        )
        info_layout.addWidget(self.info_text)
        
        layout.addWidget(info_group)
        
        # Espaciador
        layout.addStretch()
        
        return panel
        
    def create_visualization_panel(self):
        """Crea el panel de visualizaciones derecho"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        
        # Pestañas para diferentes visualizaciones
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet(f"""
            QTabWidget::pane {{
                border: 1px solid {Colors.BORDER};
                border-radius: 8px;
                background-color: {Colors.BACKGROUND};
            }}
            QTabBar::tab {{
                background-color: {Colors.CARD};
                color: {Colors.FOREGROUND};
                padding: 12px 20px;
                margin-right: 2px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
            }}
            QTabBar::tab:selected {{
                background-color: {Colors.PRIMARY};
                color: white;
            }}
            QTabBar::tab:hover {{
                background-color: {Colors.SECONDARY};
                color: white;
            }}
        """)
        
        # Pestaña de Fractales
        self.fractal_canvas = FractalCanvas(width=10, height=8)
        self.tabs.addTab(self.fractal_canvas, "🌀 Fractales")
        
        automata_widget = AutomataVisualizer()
        automata_widget.setMinimumHeight(800)  # Altura mínima garantizada
        self.tabs.addTab(automata_widget, "🔄 Autómatas")
        
        # Pestaña de Máquinas de Turing
        turing_widget = TuringMachineVisualizer()
        self.tabs.addTab(turing_widget, "⚙️ Máquinas de Turing")
        
        layout.addWidget(self.tabs)
        
        # Generar fractal inicial
        QTimer.singleShot(100, self.generate_fractal)
        
        return panel
        
    def generate_fractal(self):
        """Genera el fractal seleccionado"""
        fractal_type = self.fractal_type.currentText()
        iterations = self.iterations_slider.value()
        
        if fractal_type == "Mandelbrot":
            self.fractal_canvas.plot_mandelbrot(max_iter=iterations)
        elif fractal_type == "Julia":
            c_real = self.julia_real.value() / 100.0
            c_imag = self.julia_imag.value() / 100.0
            self.fractal_canvas.plot_julia(c_real, c_imag, max_iter=iterations)

def main():
    app = QApplication(sys.argv)
    
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Crear y mostrar ventana principal
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
