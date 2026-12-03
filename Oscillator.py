import numpy as np
import matplotlib.pyplot as plt
import math
import yaml


class Oscillator:
    def __init__(self,m,k,beta,x0):
        self.m=m
        self.v=0
        self.k=k
        self.beta=beta
        self.x=x0

    def acceleration(self):
        a = (-self.k * self.x - self.beta * self.v) / self.m
        return a

    def step(self,dt):
        self.x+=self.v*dt+self.acceleration()*(dt**2)/2
        self.v+=self.acceleration()*dt

    def get_energy(self):
        return self.v**2*self.m/2+(self.x**2*self.k/2)


class Simulator:
    def __init__(self,m,k,beta,x0):
        self.body=Oscillator(m,k,beta,x0)
    def simulate(self,t,dt):
        self.energy_hist=[self.body.get_energy()]
        self.x_hist=[0]
        self.v_hist=[0]
        self.t_hist=[0]
        steps = math.floor(t / dt)
        current_t=0
        for i in range(steps):
            self.body.step(dt)
            self.energy_hist.append(self.body.get_energy())
            current_t += dt
            self.t_hist.append(current_t)
            self.x_hist.append(self.body.x)
            self.v_hist.append(self.body.v)
        self.x_hist[0]=self.x_hist[1]

    def plot_xt(self):
        plt.plot(self.t_hist,self.x_hist)
        plt.show()
    def plot_vt(self):
        plt.plot(self.t_hist, self.v_hist)
        plt.show()
    def plot_Et(self):
        plt.plot(self.t_hist, self.energy_hist)
        plt.show()
    def plot_xv(self):
        plt.plot(self.v_hist, self.x_hist)
        plt.show()


with open('config.yaml','r', encoding='utf-8') as file:
    par = yaml.safe_load(file)

s=Simulator(par['oscillator']['m'],
            par['oscillator']['k'],
            par['oscillator']['beta'],
            par['oscillator']['x0'])
s.simulate(par['simulation']['t'],
            par['simulation']['dt'])
s.plot_xt()
s.plot_vt()
s.plot_Et()
s.plot_xv()