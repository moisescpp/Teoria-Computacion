import numpy as np
import matplotlib.pyplot as plt
from typing import Tuple, Optional

class FractalGenerator:
    """Clase base para generar diferentes tipos de fractales"""
    
    @staticmethod
    def mandelbrot_set(width: int = 800, height: int = 600, 
                      max_iter: int = 100, 
                      x_range: Tuple[float, float] = (-2.5, 1.5),
                      y_range: Tuple[float, float] = (-1.5, 1.5)) -> np.ndarray:
        """
        Genera el conjunto de Mandelbrot
        
        Args:
            width: Ancho de la imagen en píxeles
            height: Alto de la imagen en píxeles
            max_iter: Número máximo de iteraciones
            x_range: Rango en el eje real
            y_range: Rango en el eje imaginario
            
        Returns:
            Array 2D con los valores de iteración para cada punto
        """
        x = np.linspace(x_range[0], x_range[1], width)
        y = np.linspace(y_range[0], y_range[1], height)
        X, Y = np.meshgrid(x, y)
        C = X + 1j*Y
        
        Z = np.zeros_like(C)
        M = np.zeros(C.shape, dtype=int)
        
        for i in range(max_iter):
            mask = np.abs(Z) <= 2
            Z[mask] = Z[mask]**2 + C[mask]
            M[~mask & (M == 0)] = i
            
        M[M == 0] = max_iter
        return M
    
    @staticmethod
    def julia_set(c_real: float = -0.7, c_imag: float = 0.27015,
                  width: int = 800, height: int = 600, 
                  max_iter: int = 100,
                  x_range: Tuple[float, float] = (-2, 2),
                  y_range: Tuple[float, float] = (-2, 2)) -> np.ndarray:
        """
        Genera el conjunto de Julia
        
        Args:
            c_real: Parte real del parámetro complejo
            c_imag: Parte imaginaria del parámetro complejo
            width: Ancho de la imagen en píxeles
            height: Alto de la imagen en píxeles
            max_iter: Número máximo de iteraciones
            x_range: Rango en el eje real
            y_range: Rango en el eje imaginario
            
        Returns:
            Array 2D con los valores de iteración para cada punto
        """
        x = np.linspace(x_range[0], x_range[1], width)
        y = np.linspace(y_range[0], y_range[1], height)
        X, Y = np.meshgrid(x, y)
        Z = X + 1j*Y
        
        c = complex(c_real, c_imag)
        M = np.zeros(Z.shape, dtype=int)
        
        for i in range(max_iter):
            mask = np.abs(Z) <= 2
            Z[mask] = Z[mask]**2 + c
            M[~mask & (M == 0)] = i
            
        M[M == 0] = max_iter
        return M
    
    @staticmethod
    def sierpinski_triangle(iterations: int = 10000) -> Tuple[np.ndarray, np.ndarray]:
        """
        Genera el triángulo de Sierpinski usando el método del caos
        
        Args:
            iterations: Número de puntos a generar
            
        Returns:
            Tupla con arrays de coordenadas x e y
        """
        # Vértices del triángulo
        vertices = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3)/2]])
        
        # Punto inicial aleatorio
        point = np.random.rand(2)
        points_x = []
        points_y = []
        
        for _ in range(iterations):
            # Elegir vértice aleatorio
            vertex = vertices[np.random.randint(0, 3)]
            # Mover punto hacia el vértice (punto medio)
            point = (point + vertex) / 2
            points_x.append(point[0])
            points_y.append(point[1])
            
        return np.array(points_x), np.array(points_y)
    
    @staticmethod
    def burning_ship(width: int = 800, height: int = 600, 
                    max_iter: int = 100,
                    x_range: Tuple[float, float] = (-2.5, 1.5),
                    y_range: Tuple[float, float] = (-2, 1)) -> np.ndarray:
        """
        Genera el fractal Burning Ship
        
        Args:
            width: Ancho de la imagen en píxeles
            height: Alto de la imagen en píxeles
            max_iter: Número máximo de iteraciones
            x_range: Rango en el eje real
            y_range: Rango en el eje imaginario
            
        Returns:
            Array 2D con los valores de iteración para cada punto
        """
        x = np.linspace(x_range[0], x_range[1], width)
        y = np.linspace(y_range[0], y_range[1], height)
        X, Y = np.meshgrid(x, y)
        C = X + 1j*Y
        
        Z = np.zeros_like(C)
        M = np.zeros(C.shape, dtype=int)
        
        for i in range(max_iter):
            mask = np.abs(Z) <= 2
            # La diferencia con Mandelbrot: usar valor absoluto de las partes
            Z[mask] = (np.abs(Z[mask].real) + 1j*np.abs(Z[mask].imag))**2 + C[mask]
            M[~mask & (M == 0)] = i
            
        M[M == 0] = max_iter
        return M

class ColorSchemes:
    """Esquemas de colores para fractales"""
    
    VIRIDIS = 'viridis'
    PLASMA = 'plasma'
    INFERNO = 'inferno'
    MAGMA = 'magma'
    CUSTOM_BLUE = 'Blues'
    CUSTOM_GREEN = 'Greens'
    
    @staticmethod
    def get_custom_colormap():
        """Crea un mapa de colores personalizado basado en el diseño"""
        from matplotlib.colors import LinearSegmentedColormap
        
        colors = ['#ffffff', '#10b981', '#059669', '#047857', '#065f46']
        n_bins = 256
        cmap = LinearSegmentedColormap.from_list('custom', colors, N=n_bins)
        return cmap
