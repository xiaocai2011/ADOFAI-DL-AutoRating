import torch
from adobase import ADOFAILevel
from convert_data import level_to_kps

model = torch.load('./model.pt', weights_only=False)
model = model.eval()

while True:
    try:
        level_path = input('请输入谱面文件路径 > ').replace('\\', '/')
        level = ADOFAILevel.load(level_path)
    except FileNotFoundError:
        print(f'竟敢骗本喵！\"{level_path}\"这张谱子根本就不存在喵！罚你再输入一次！')
        continue
    break

level_input_data = torch.tensor([level_to_kps(level)], dtype=torch.float32, device='cuda')

rating_index = round(float(model(level_input_data)[0]))
pgu_rating_index = (rating_index - 1) // 20
rating_index = rating_index - pgu_rating_index * 20
if pgu_rating_index == 0:
    pgu_rating = 'P'
elif pgu_rating_index == 1:
    pgu_rating = 'G'
elif pgu_rating_index == 2:
    pgu_rating = 'U'
else:
    pgu_rating = '?'

if pgu_rating == '?':
    print(f'本喵觉得你这谱子太逆天了不做评价（评级为\"?\"）')
else:
    print(f'本喵觉得这谱子应该是{pgu_rating}{rating_index}喵')

input('按任意键退出')