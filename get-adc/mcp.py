import time

from adc_plot import plot_sampling_period_hist, plot_voltage_vs_time
from mcp3021_driver import MCP3021


adc_dynamic_range = 5.0
duration = 5.0

adc = MCP3021(adc_dynamic_range)
voltage_values = []
time_values = []

try:
    start_time = time.time()

    while time.time() - start_time < duration:
        voltage_values.append(adc.get_voltage())
        time_values.append(time.time() - start_time)

    plot_voltage_vs_time(time_values, voltage_values, adc_dynamic_range)
    plot_sampling_period_hist(time_values)

finally:
    adc.deinit()

