"""
@ FileName: convert_data
@ Project: AutoRating
@ Coder: XCXC2011
@ Date: 2025/7/4.
"""

from adobase import ADOFAILevel

def level_to_kps(level: ADOFAILevel):
    result = []
    floors = level.data.get('angleData')
    if floors is None:
        return None
    settings = level.data.get('settings')
    bpm = settings['bpm'] * settings['pitch'] / 100
    offset = settings['offset']
    true_bpm = bpm
    twirl = False
    shit = False

    for index in range(len(floors)):
        angle = floors[index]
        if angle == 999:
            if level.get_tile_event(index, 'Twirl'):
                twirl = not twirl
            for event in level.get_tile_event(index, 'SetSpeed'):
                if event['speedType'] == 'Multiplier':
                    true_bpm = true_bpm * event['bpmMultiplier']
                elif event['speedType'] == 'Bpm':
                    true_bpm = event['beatsPerMinute']
            shit = True
            continue

        speed_events = level.get_tile_event(index, 'SetSpeed')
        pause_events = level.get_tile_event(index, 'Pause')
        for event in speed_events:
            if event['speedType'] == 'Multiplier':
                true_bpm = true_bpm * event['bpmMultiplier']
            elif event['speedType'] == 'Bpm':
                true_bpm = event['beatsPerMinute']

        if index != 0:
            if shit:
                true_angle = 180 - angle - true_angle_
                shit = not shit
            else:
                true_angle = 180 - (angle - floors[index - 1])
        else:
            true_angle = 180 - angle

        if level.get_tile_event(index, 'Twirl'):
            twirl = not twirl
        if twirl:
            true_angle = 360 - true_angle
        if pause_events:
            true_angle += pause_events[-1]['duration'] * 180

        if index != len(floors) - 1:
            if floors[index + 1] == 999:
                true_angle_ = true_angle
        result.append([true_bpm])


    return result

if __name__ == '__main__':
    print(level_to_kps(ADOFAILevel.load("C:/Program Files (x86)/Steam/steamapps/common/A Dance of Fire and Ice/CustomSongs/level.adofai")))