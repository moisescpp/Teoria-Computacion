from typing import Dict, List, Set, Tuple, Optional
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np

class FiniteAutomaton:
    """Simulador de Autómata Finito Determinista (AFD)"""
    
    def __init__(self, states: Set[str], alphabet: Set[str], 
                 transitions: Dict[Tuple[str, str], str],
                 initial_state: str, final_states: Set[str]):
        """
        Inicializa el autómata finito
        
        Args:
            states: Conjunto de estados
            alphabet: Alfabeto de entrada
            transitions: Función de transición {(estado, símbolo): nuevo_estado}
            initial_state: Estado inicial
            final_states: Conjunto de estados finales
        """
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.initial_state = initial_state
        self.final_states = final_states
        self.current_state = initial_state
        self.history = [initial_state]
        
    def reset(self):
        """Reinicia el autómata al estado inicial"""
        self.current_state = self.initial_state
        self.history = [self.initial_state]
        
    def step(self, symbol: str) -> bool:
        """
        Ejecuta un paso de la simulación
        
        Args:
            symbol: Símbolo de entrada
            
        Returns:
            True si la transición es válida, False en caso contrario
        """
        if symbol not in self.alphabet:
            return False
            
        transition_key = (self.current_state, symbol)
        if transition_key not in self.transitions:
            return False
            
        self.current_state = self.transitions[transition_key]
        self.history.append(self.current_state)
        return True
        
    def simulate(self, input_string: str) -> Tuple[bool, List[str]]:
        """
        Simula el autómata con una cadena de entrada completa
        
        Args:
            input_string: Cadena de entrada
            
        Returns:
            Tupla (aceptada, historial_de_estados)
        """
        self.reset()
        
        for symbol in input_string:
            if not self.step(symbol):
                return False, self.history
                
        accepted = self.current_state in self.final_states
        return accepted, self.history
        
    def visualize(self, ax, highlight_current=True):
        """
        Visualiza el autómata en un gráfico
        
        Args:
            ax: Axes de matplotlib
            highlight_current: Si resaltar el estado actual
        """
        ax.clear()
        
        # Posiciones de los estados (disposición circular)
        n_states = len(self.states)
        angles = np.linspace(0, 2*np.pi, n_states, endpoint=False)
        radius = 2
        
        state_positions = {}
        states_list = list(self.states)
        
        for i, state in enumerate(states_list):
            x = radius * np.cos(angles[i])
            y = radius * np.sin(angles[i])
            state_positions[state] = (x, y)
            
        # Dibujar estados
        for state, (x, y) in state_positions.items():
            # Color del estado
            if state == self.current_state and highlight_current:
                color = '#059669'  # Verde primario
                text_color = 'white'
            elif state in self.final_states:
                color = '#10b981'  # Verde secundario
                text_color = 'white'
            else:
                color = '#f1f5f9'  # Gris claro
                text_color = '#475569'
                
            # Círculo del estado
            circle = patches.Circle((x, y), 0.3, facecolor=color, 
                                  edgecolor='#475569', linewidth=2)
            ax.add_patch(circle)
            
            # Texto del estado
            ax.text(x, y, state, ha='center', va='center', 
                   fontweight='bold', color=text_color, fontsize=12)
            
            # Doble círculo para estados finales
            if state in self.final_states:
                outer_circle = patches.Circle((x, y), 0.35, fill=False,
                                            edgecolor='#475569', linewidth=2)
                ax.add_patch(outer_circle)
                
        # Dibujar transiciones
        for (from_state, symbol), to_state in self.transitions.items():
            from_pos = state_positions[from_state]
            to_pos = state_positions[to_state]
            
            if from_state == to_state:
                # Auto-transición (bucle)
                loop_center = (from_pos[0], from_pos[1] + 0.6)
                loop = patches.Circle(loop_center, 0.2, fill=False,
                                    edgecolor='#10b981', linewidth=2)
                ax.add_patch(loop)
                ax.text(loop_center[0], loop_center[1], symbol,
                       ha='center', va='center', fontweight='bold',
                       bbox=dict(boxstyle="round,pad=0.3", facecolor='white'))
            else:
                # Transición normal
                dx = to_pos[0] - from_pos[0]
                dy = to_pos[1] - from_pos[1]
                length = np.sqrt(dx**2 + dy**2)
                
                # Ajustar para que la flecha no se superponga con los círculos
                start_x = from_pos[0] + 0.3 * dx / length
                start_y = from_pos[1] + 0.3 * dy / length
                end_x = to_pos[0] - 0.3 * dx / length
                end_y = to_pos[1] - 0.3 * dy / length
                
                ax.annotate('', xy=(end_x, end_y), xytext=(start_x, start_y),
                           arrowprops=dict(arrowstyle='->', color='#10b981',
                                         lw=2, shrinkA=0, shrinkB=0))
                
                # Etiqueta de la transición
                mid_x = (start_x + end_x) / 2
                mid_y = (start_y + end_y) / 2
                ax.text(mid_x, mid_y, symbol, ha='center', va='center',
                       fontweight='bold', 
                       bbox=dict(boxstyle="round,pad=0.3", facecolor='white'))
        
        # Flecha de estado inicial
        init_pos = state_positions[self.initial_state]
        ax.annotate('', xy=(init_pos[0] - 0.3, init_pos[1]),
                   xytext=(init_pos[0] - 0.8, init_pos[1]),
                   arrowprops=dict(arrowstyle='->', color='#059669', lw=3))
        ax.text(init_pos[0] - 1.1, init_pos[1], 'Inicio', ha='center', va='center',
               fontweight='bold', color='#059669')
        
        ax.set_xlim(-3.5, 3.5)
        ax.set_ylim(-3.5, 3.5)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_title('Autómata Finito Determinista', 
                    fontsize=14, fontweight='bold', color='#475569')

def create_example_automaton() -> FiniteAutomaton:
    """Crea un autómata de ejemplo que acepta cadenas con número par de 1s"""
    states = {'q0', 'q1'}
    alphabet = {'0', '1'}
    transitions = {
        ('q0', '0'): 'q0',
        ('q0', '1'): 'q1',
        ('q1', '0'): 'q1',
        ('q1', '1'): 'q0'
    }
    initial_state = 'q0'
    final_states = {'q0'}
    
    return FiniteAutomaton(states, alphabet, transitions, initial_state, final_states)

def create_binary_divisible_by_3() -> FiniteAutomaton:
    """Crea un autómata que acepta números binarios divisibles por 3"""
    states = {'q0', 'q1', 'q2'}
    alphabet = {'0', '1'}
    transitions = {
        ('q0', '0'): 'q0',
        ('q0', '1'): 'q1',
        ('q1', '0'): 'q2',
        ('q1', '1'): 'q0',
        ('q2', '0'): 'q1',
        ('q2', '1'): 'q2'
    }
    initial_state = 'q0'
    final_states = {'q0'}
    
    return FiniteAutomaton(states, alphabet, transitions, initial_state, final_states)
