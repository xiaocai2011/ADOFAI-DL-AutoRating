import torch
import json
from model import device
from adobase import ADOFAILevel
from convert_data import level_to_bpm

model = torch.load('./lmodel_v3.pt', weights_only=False)
model = model.eval()
vocab = json.load(open('difficulty_index_.json', 'r', encoding='utf-8'))

while True:
    try:
        level_path = input('请输入谱面文件路径 > ').replace('\\', '/')
        level = ADOFAILevel.load(level_path)
    except FileNotFoundError:
        print(f'竟敢骗本喵！\"{level_path}\"这张谱子根本就不存在喵！罚你再输入一次！')
        continue
    break

level_input_data = level_to_bpm(level)

out = model(torch.tensor([level_input_data], dtype=torch.float32, device=device))[0]
out_max = torch.max(out)

for i in range(len(out)):
    if out[i] == out_max:
        index = str(i)
        break
    else:
        index = None

if index is None:
    difficulty = "?"
else:
    difficulty = vocab[index]

print(f'本喵觉得这谱子应该是{difficulty}喵')

input('按任意键退出')