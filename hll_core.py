import math
from murmur3 import murmur3_64

class HyperLogLog:
    def __init__(self, p=10):

        self.p = p
        self.m = 1 << p  # (2^p)
        self.registers = [0] * self.m
        
        if self.m == 16: self.alpha = 0.673
        elif self.m == 32: self.alpha = 0.697
        elif self.m == 64: self.alpha = 0.709
        else: self.alpha = 0.7213 / (1 + 1.079 / self.m)

    def _get_rho(self, w, max_width):
        if w == 0:
            return max_width + 1
        
        binary_w = bin(w)[2:].zfill(max_width) 
        return binary_w.find('1') + 1

    def add(self, item):
        x = murmur3_64(item)

        idx = x >> (64 - self.p)

        w = x & ((1 << (64 - self.p)) - 1)

        rho = self._get_rho(w, 64 - self.p)

        self.registers[idx] = max(self.registers[idx], rho)

    def count(self):

        z = sum(2.0 ** -reg for reg in self.registers)

        estimate = self.alpha * (self.m ** 2) / z

        if estimate <= 2.5 * self.m:
            v = self.registers.count(0) 
            if v > 0:
                estimate = self.m * math.log(self.m / v)
                
        return int(estimate)