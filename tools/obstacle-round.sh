#!/usr/bin/env bash
# Full Obstacle round on our car: start inside the parking space, leave it with short timed moves, drive three
# laps, park partly and finish with the timed moves that left the car parallel in our test.
# It uses car_picam_park_round.yaml (the size of our practice parking space). Extra car.launch settings go after it:
#
#   bash tools/obstacle-round.sh                                    # the tested command
#   bash tools/obstacle-round.sh direction:=cw park_fixed_sense:=2
set -eo pipefail
REPO=$(cd "$(dirname "$0")/.." && pwd)
exec bash "$REPO/tools/car-run.sh" obstacle start_lot:=true \
    strategy_params:="$REPO/install/robotek_obstacle_v3/share/robotek_obstacle_v3/config/car_picam_park_round.yaml" \
    motor_rps_per_mps:=8.0 motor_min_rps:=2 recover_back:=0.3 lot_exit_speed:=0.2 \
    lot_exit_steps:='L+0.25 R-0.3 L+0.25 R-0.3 L+0.25 R-0.3 C-0.2' "$@"
