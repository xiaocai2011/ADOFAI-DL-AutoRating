"""
@ FileName: model
@ Project: AutoRating
@ Coder: XCXC2011
@ Date: 2025/7/4.
"""

from torch import nn, float32, tensor, arange, zeros, exp, log, cos, sin

class Model(nn.Module):
    def __init__(self):
        super(Model, self).__init__()

        self.rnn = nn.RNN(
            input_size=1,
            hidden_size=512,
            num_layers=2,
            nonlinearity='tanh',
            bias=True,
            batch_first=True,
            dtype=float32,
            device='cuda'
        )
        self.linear = nn.Linear(512, 1, dtype=float32, device='cuda')

    def forward(self, x):
        hidden, _ = self.rnn(x)
        hidden = hidden[-1, :]
        out = self.linear(hidden)

        return out

class TransformerModel(nn.Module):
    def __init__(self):
        super().__init__()

        self.embedding = nn.Linear(1, 512, dtype=float32, device='cuda')

        encoder_layer = nn.TransformerEncoderLayer(
            d_model=512,
            nhead=16,
            dim_feedforward=1024,
            dropout=0.1,
            activation='relu',
            batch_first=True,
            device='cuda',
            dtype=float32
        )
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=4)
        self.linear = nn.Linear(512, 1, dtype=float32, device='cuda')

    def forward(self, x):
        x = self.embedding(x)  # shape: (batch_size, seq_len, 512)

        # 动态生成位置编码
        seq_len = x.size(1)
        pos_encoding = self._get_positional_encoding(seq_len, x.size(2), x.device)
        x = x + pos_encoding  # 广播加法

        hidden = self.transformer(x)
        out = hidden[:, -1, :]
        out = self.linear(out)

        return out

    def _get_positional_encoding(self, seq_len, d_model, device):
        position = arange(seq_len, dtype=float32, device=device).unsqueeze(1)  # (seq_len, 1)
        div_term = exp(arange(0, d_model, 2, dtype=float32, device=device) * (-log(tensor(10000.0)) / d_model))
        pe = zeros(seq_len, d_model, dtype=float32, device=device)
        pe[:, 0::2] = sin(position * div_term)
        pe[:, 1::2] = cos(position * div_term)
        return pe.unsqueeze(0)  # shape: (1, seq_len, d_model)

class LSTMModel(nn.Module):
    def __init__(self):
        super(LSTMModel, self).__init__()

        self.rnn = nn.LSTM(
            input_size=1,
            hidden_size=768,
            num_layers=1,
            bias=True,
            batch_first=True,
            dtype=float32,
            device='cuda'
        )
        self.linear = nn.Linear(768, 1, dtype=float32, device='cuda')

    def forward(self, x):
        hidden, _ = self.rnn(x)
        hidden = hidden[:, -1, :]
        out = self.linear(hidden)

        return out


if __name__ == '__main__':
    model = Model()
    print(
        model.forward(
            tensor(
                [[1], [1], [2], [333], [145]],
                dtype=float32,
                device='cuda'
            )
        )
    )