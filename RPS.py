# The example function below keeps track of the opponent's history and plays whatever the opponent played two plays ago. It is not a very good player so you will need to change the code to pass the challenge.

N = 3

def player(
    prev_opponent_play,
    opponent_history=[],
    my_history=[],
    play_order=[{}],
    my_play_order=[{}],
    scores=[0, 0],
    last_preds=[["R", "R"]]):

    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}

    if not prev_opponent_play:
        opponent_history.clear()
        my_history.clear()
        play_order[0].clear()
        my_play_order[0].clear()
        scores[:] = [0, 0]
        last_preds[0] = ["R", "R"]
        my_play = "R"
        my_history.append(my_play)
        return my_play

    for i in range(2):
        if last_preds[0][i] == prev_opponent_play:
            scores[i] += 1

    opponent_history.append(prev_opponent_play)

    if len(opponent_history) >= N:
        last_N = "".join(opponent_history[-N:])
        play_order[0][last_N] = play_order[0].get(last_N, 0) + 1

    if len(my_history) >= 2:
        my_pair = "".join(my_history[-2:])
        my_play_order[0][my_pair] = my_play_order[0].get(my_pair, 0) + 1

    prefix = "".join(opponent_history[-(N - 1):])
    sub_order = {m: play_order[0].get(prefix + m, 0) for m in ("R", "P", "S")}
    if any(sub_order.values()):
        pred_markov = max(sub_order, key=sub_order.get)
    else:
        last_few = opponent_history[-5:]
        pred_markov = max(set(last_few), key=last_few.count)

    last_my = my_history[-1]
    my_counts = {m: my_play_order[0].get(last_my + m, 0) for m in ("R", "P", "S")}
    predicted_my_next = max(my_counts, key=my_counts.get)
    pred_abbey = ideal_response[predicted_my_next]

    last_preds[0] = [pred_markov, pred_abbey]

    final_pred = pred_markov if scores[0] >= scores[1] else pred_abbey
    my_play = ideal_response[final_pred]
    my_history.append(my_play)
    return my_play