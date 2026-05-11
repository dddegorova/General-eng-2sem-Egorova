import numpy
import time
def get_sin_wave_amplitude(freq, time):
    return (numpy.sin(2 * numpy.pi * freq * time) + 1) / 2
def wait_for_sampling_period(sampling_frequency):
    time.sleep(1 / sampling_frequency)
def get_triangle_amplitude(freq, time):
    T = 1/freq
    x = time%T
    if x<=T/2:
        return (2/T)*x
    return 1-(2/T)*(x-T/2)