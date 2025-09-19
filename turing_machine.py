from typing import Dict, List, Tuple, Optional, Union
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from enum import Enum

class Direction(Enum):
    LEFT = -1
    RIGHT = 1
    STAY = 0

class TuringMachine:
    """Simulador de Máquina de Turing"""
    
    def __init__(self, states: set, alphabet: set, tape_alphabet: set,
                 transitions: Dict[Tuple[str, str], Tuple[str, str, Direction]],
                 initial_state: str, blank_symbol: str, final_states: set):
        """
        Inicializa la Máquina de Turing
        
        Args:
            states: Conjunto de estados
            alphabet: Alfabeto de entrada
            tape_alphabet: Alfabeto de la cinta
            transitions: Función de transición {(estado, símbolo): (nuevo_estado, escribir, mover)}
            initial_state: Estado inicial
            blank_symbol: Símbolo en blanco
            final_states: Estados finales
        """
        self.states = states
        self.alphabet = alphabet
        self.tape_alphabet = tape_alphabet
        self.transitions = transitions
        self.initial_state = initial_state
        self.blank_symbol = blank_symbol
        self.final_states = final_states
        
        # Estado de la máquina
        self.current_state = initial_state
        self.tape = {}  # Diccionario para representar la cinta infinita
        self.head_position = 0
        self.step_count = 0
        self.history = []
        
    def reset(self, input_string: str = ""):
        """Reinicia la máquina con una cadena de entrada"""
        self.current_state = self.initial_state
        self.tape = {}
        self.head_position = 0
        self.step_count = 0
        self.history = []
        
        # Cargar la cadena de entrada en la cinta
        for i, symbol in enumerate(input_string):
            self.tape[i] = symbol
            
    def read_tape(self) -> str:
        """Lee el símbolo actual de la cinta"""
        return self.tape.get(self.head_position, self.blank_symbol)
        
    def write_tape(self, symbol: str):
        """Escribe un símbolo en la posición actual de la cinta"""
        if symbol == self.blank_symbol:
            # Eliminar símbolos en blanco para mantener la cinta limpia
            if self.head_position in self.tape:
                del self.tape[self.head_position]
        else:
            self.tape[self.head_position] = symbol
            
    def move_head(self, direction: Direction):
        """Mueve el cabezal en la dirección especificada"""
        self.head_position += direction.value
        
    def step(self) -> bool:
        """
        Ejecuta un paso de la máquina
        
        Returns:
            True si se pudo ejecutar el paso, False si no hay transición válida
        """
        if self.current_state in self.final_states:
            return False  # Ya está en estado final
            
        current_symbol = self.read_tape()
        transition_key = (self.current_state, current_symbol)
        
        if transition_key not in self.transitions:
            return False  # No hay transición válida
            
        new_state, write_symbol, move_direction = self.transitions[transition_key]
        
        # Guardar estado actual en el historial
        self.history.append({
            'step': self.step_count,
            'state': self.current_state,
            'head_position': self.head_position,
            'tape_symbol': current_symbol,
            'tape_content': dict(self.tape),
            'action': f"({self.current_state}, {current_symbol}) → ({new_state}, {write_symbol}, {move_direction.name})"
        })
        
        # Ejecutar transición
        self.write_tape(write_symbol)
        self.current_state = new_state
        self.move_head(move_direction)
        self.step_count += 1
        
        return True
        
    def run(self, max_steps: int = 1000) -> Tuple[bool, str]:
        """
        Ejecuta la máquina hasta que se detenga o alcance el máximo de pasos
        
        Args:
            max_steps: Número máximo de pasos a ejecutar
            
        Returns:
            Tupla (aceptada, resultado)
        """
        steps = 0
        while steps < max_steps:
            if not self.step():
                break
            steps += 1
            
        if steps >= max_steps:
            return False, "Máximo de pasos alcanzado"
        elif self.current_state in self.final_states:
            return True, "Cadena aceptada"
        else:
            return False, "Cadena rechazada"
            
    def get_tape_content(self, window_size: int = 10) -> Tuple[List[str], int]:
        """
        Obtiene el contenido de la cinta en una ventana alrededor del cabezal
        
        Args:
            window_size: Tamaño de la ventana (símbolos a cada lado del cabezal)
            
        Returns:
            Tupla (contenido_cinta, posición_cabezal_relativa)
        """
        start_pos = self.head_position - window_size
        end_pos = self.head_position + window_size + 1
        
        tape_content = []
        for pos in range(start_pos, end_pos):
            tape_content.append(self.tape.get(pos, self.blank_symbol))
            
        head_relative_pos = window_size
        return tape_content, head_relative_pos
        
    def visualize_tape(self, ax, window_size: int = 8):
        """
        Visualiza la cinta de la máquina de Turing
        
        Args:
            ax: Axes de matplotlib
            window_size: Tamaño de la ventana de visualización
        """
        ax.clear()
        
        tape_content, head_pos = self.get_tape_content(window_size)
        
        # Dibujar celdas de la cinta
        cell_width = 0.8
        cell_height = 0.6
        
        for i, symbol in enumerate(tape_content):
            x = i * cell_width
            y = 0
            
            # Color de la celda
            if i == head_pos:
                # Celda bajo el cabezal
                color = '#059669'
                text_color = 'white'
            else:
                color = 'white'
                text_color = '#475569'
                
            # Dibujar celda
            rect = patches.Rectangle((x, y), cell_width, cell_height,
                                   linewidth=2, edgecolor='#475569',
                                   facecolor=color)
            ax.add_patch(rect)
            
            # Símbolo en la celda
            display_symbol = symbol if symbol != self.blank_symbol else '□'
            ax.text(x + cell_width/2, y + cell_height/2, display_symbol,
                   ha='center', va='center', fontsize=14, fontweight='bold',
                   color=text_color)
                   
        # Dibujar cabezal
        head_x = head_pos * cell_width + cell_width/2
        head_y = cell_height + 0.2
        
        # Flecha del cabezal
        ax.annotate('', xy=(head_x, cell_height), xytext=(head_x, head_y),
                   arrowprops=dict(arrowstyle='->', color='#059669', lw=3))
        ax.text(head_x, head_y + 0.1, 'Cabezal', ha='center', va='bottom',
               fontweight='bold', color='#059669')
        
        # Información del estado
        ax.text(len(tape_content) * cell_width / 2, -0.5,
               f'Estado: {self.current_state} | Paso: {self.step_count}',
               ha='center', va='center', fontsize=12, fontweight='bold',
               bbox=dict(boxstyle="round,pad=0.5", facecolor='#f1f5f9'))
        
        ax.set_xlim(-0.5, len(tape_content) * cell_width)
        ax.set_ylim(-1, head_y + 0.5)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_title('Cinta de la Máquina de Turing', 
                    fontsize=14, fontweight='bold', color='#475569')

def create_binary_increment_tm() -> TuringMachine:
    """Crea una máquina de Turing que incrementa un número binario en 1"""
    states = {'q0', 'q1', 'q2', 'qf'}
    alphabet = {'0', '1'}
    tape_alphabet = {'0', '1', '□'}
    
    transitions = {
        # Ir al final del número
        ('q0', '0'): ('q0', '0', Direction.RIGHT),
        ('q0', '1'): ('q0', '1', Direction.RIGHT),
        ('q0', '□'): ('q1', '□', Direction.LEFT),
        
        # Incrementar desde el final
        ('q1', '0'): ('qf', '1', Direction.STAY),  # 0 -> 1, terminar
        ('q1', '1'): ('q1', '0', Direction.LEFT),  # 1 -> 0, continuar (acarreo)
        ('q1', '□'): ('qf', '1', Direction.STAY),  # Inicio, agregar 1
    }
    
    initial_state = 'q0'
    blank_symbol = '□'
    final_states = {'qf'}
    
    return TuringMachine(states, alphabet, tape_alphabet, transitions,
                        initial_state, blank_symbol, final_states)

def create_palindrome_checker_tm() -> TuringMachine:
    """Crea una máquina de Turing que verifica si una cadena es palíndromo"""
    states = {'q0', 'q1', 'q2', 'q3', 'q4', 'qaccept', 'qreject'}
    alphabet = {'a', 'b'}
    tape_alphabet = {'a', 'b', 'X', '□'}
    
    transitions = {
        # Estado inicial
        ('q0', 'a'): ('q1', 'X', Direction.RIGHT),
        ('q0', 'b'): ('q2', 'X', Direction.RIGHT),
        ('q0', 'X'): ('q0', 'X', Direction.RIGHT),
        ('q0', '□'): ('qaccept', '□', Direction.STAY),
        
        # Buscar 'a' al final
        ('q1', 'a'): ('q1', 'a', Direction.RIGHT),
        ('q1', 'b'): ('q1', 'b', Direction.RIGHT),
        ('q1', 'X'): ('q1', 'X', Direction.RIGHT),
        ('q1', '□'): ('q3', '□', Direction.LEFT),
        
        # Buscar 'b' al final
        ('q2', 'a'): ('q2', 'a', Direction.RIGHT),
        ('q2', 'b'): ('q2', 'b', Direction.RIGHT),
        ('q2', 'X'): ('q2', 'X', Direction.RIGHT),
        ('q2', '□'): ('q4', '□', Direction.LEFT),
        
        # Verificar 'a' al final
        ('q3', 'a'): ('q0', 'X', Direction.LEFT),
        ('q3', 'X'): ('q3', 'X', Direction.LEFT),
        ('q3', 'b'): ('qreject', 'b', Direction.STAY),
        
        # Verificar 'b' al final
        ('q4', 'b'): ('q0', 'X', Direction.LEFT),
        ('q4', 'X'): ('q4', 'X', Direction.LEFT),
        ('q4', 'a'): ('qreject', 'a', Direction.STAY),
    }
    
    initial_state = 'q0'
    blank_symbol = '□'
    final_states = {'qaccept', 'qreject'}
    
    return TuringMachine(states, alphabet, tape_alphabet, transitions,
                        initial_state, blank_symbol, final_states)
