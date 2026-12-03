"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


EXPECTED_BAKE_TIME = 40
MINUTES_PER_LAYER = 2

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time
def preparation_time_in_minutes(number_of_layers):
    """Calculate the time spent preparing all the layers of the lasagna.

    Parameters:
        number_of_layers (int): number of layers in the lasagna.

    Returns:
        int: The time (in minutes) spent to prepare the lasagna depending of 
	of the time each layer needs to be prepared.
    """
    return number_of_layers * MINUTES_PER_LAYER
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the time for preparation and baking elapsed.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.
	number_of_layers (int): the number of layers in the lasagna
    Returns:
        int: The total time elapsed (in minutes) preparing and baking the lasagna.
    Function that takes the number of layers in the lasagna and the time each layer 
    needs to be prepared and add the time already spent baking this miammiam lasagna
    return total elapsed minutes
    """
    return number_of_layers * MINUTES_PER_LAYER + elapsed_bake_time
