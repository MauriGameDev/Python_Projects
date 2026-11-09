#Quiz the user on state capitals and report the results.

import random


def main():
    capitals = {
        'Illinois': 'Springfield',
        'Indiana': 'Indianapolis',
        'Wisconsin': 'Madison',
        'Michigan': 'Lansing',
        'Ohio': 'Columbus',
        'Iowa': 'Des Moines',
        'Missouri': 'Jefferson City',
        'California': 'Sacramento',
        'Texas': 'Austin',
        'Florida': 'Tallahassee',
        'New York': 'Albany',
        'Hawaii': 'Honolulu',
        'Wyoming': 'Cheyenne',
        'New Hampshire': 'Concord',
        'Colorado': 'Denver'
    }
    states = list(capitals.keys())
    correct = 0
    incorrect = 0

    while True:
        state = random.choice(states)
        answer = input('What is the capital of ' + state +
                       '? (or enter 0 to quit): ').strip()

        if answer == '0':
            break

        if answer.lower() == capitals[state].lower():
            print('That is correct.')
            correct += 1
        else:
            print('That is incorrect. The capital is ' + capitals[state] + '.')
            incorrect += 1

    print('You had', correct, 'correct responses and', incorrect,
          'incorrect responses.')


if __name__ == '__main__':
    main()
