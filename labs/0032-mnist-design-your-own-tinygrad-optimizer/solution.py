from tinygrad import Tensor
from tinygrad.nn.optim import Optimizer


class MyOptimizer(Optimizer):
    def __init__(self, params, lr=1e-3, beta1=0.9, beta2=0.999, eps=1e-8):
        super().__init__(params, lr)
        self.beta1 = beta1
        self.beta2 = beta2
        self.eps = eps
        self.t = 0
        self.m = [Tensor.zeros(*p.shape, requires_grad=False) for p in self.params]
        self.v = [Tensor.zeros(*p.shape, requires_grad=False) for p in self.params]

    def schedule_step(self):
        self.t += 1
        out = []
        for i, p in enumerate(self.params):
            if p.grad is None:
                continue
            g = p.grad
            new_m = self.beta1 * self.m[i] + (1 - self.beta1) * g
            new_v = self.beta2 * self.v[i] + (1 - self.beta2) * g * g
            out.append(self.m[i].assign(new_m))
            out.append(self.v[i].assign(new_v))
            m_hat = new_m / (1 - self.beta1 ** self.t)
            v_hat = new_v / (1 - self.beta2 ** self.t)
            out.append(p.assign(p - self.lr * m_hat / (v_hat.sqrt() + self.eps)))
        return out