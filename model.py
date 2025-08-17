"""
@ FileName: model
@ Project: AutoRating
@ Coder: XCXC2011
@ Date: 2025/7/4.
"""

from torch import nn, float32, tensor, arange, zeros, exp, log, cos, sin, cat
from torch.nn.functional import relu, softmax

device = 'cuda:2'

class LSTMModel(nn.Module):
    def __init__(self):
        super(LSTMModel, self).__init__()

        self.cnn = nn.Conv1d(
            in_channels=1,
            out_channels=64,
            kernel_size=16,
            stride=1,
            padding=0,
            dtype=float32,
            device=device
        )
        self.rnn = nn.LSTM(
            input_size=64,
            hidden_size=1024,
            num_layers=1,
            bias=True,
            batch_first=True,
            dtype=float32,
            device=device
        )
        self.linear_layer = nn.Sequential(
            nn.Linear(1024, 512, dtype=float32, device=device),
            nn.ReLU(),
            nn.Linear(512, 128, dtype=float32, device=device),
            nn.ReLU(),
            nn.Linear(128, 60, dtype=float32, device=device),
            nn.ReLU()
        )

    def forward(self, x):
        x = relu(self.cnn(x)).reshape(1, -1, 64)
        hidden, _ = self.rnn(x)
        hidden = hidden[:, -1, :]
        x = self.linear_layer(hidden)
        out = softmax(x, dim=1)

        return out