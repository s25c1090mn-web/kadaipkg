#!/bin/bash
# SPDX-FileCopyrightText: 2026 SakuyaFukui
# SPDX-License-Identifier: BSD-3-Clause
apt-get update
apt-get install -y python3-matplotlib
set -e
source /opt/ros/jazzy/setup.bash
dir="${1:-$GITHUB_WORKSPACE}"
cd "$dir/ros2_ws" 
colcon build
source install/setup.bash
echo "===== launch source ====="
find src/kadaipkg -maxdepth 3 -type f | sort
echo "===== installed launch ====="
find install/kadaipkg/share/kadaipkg -maxdepth 3 -type f | sort

echo "===== setup.py glob ====="
cd src/kadaipkg
python3 -c "from glob import glob; print(glob('launch/*.launch.py'))"
cd ../..
#実行

# 10秒間 launch を実行
LOG=/tmp/kadaipkg.log
timeout 10 ros2 launch kadaipkg talk_listener.launch.py \
    > "$LOG" 2>&1 || [ $? -eq 124 ]
# ログ表示
cat "$LOG"
# ログの書き込み完了を少し待つ
sleep 2
#判定
LOG=/tmp/kadaipkg.log
# 通信確認
# ログの書き込み完了を少し待つ
sleep 2
LOG=/tmp/kadaipkg.log

timeout 10 ros2 launch kadaipkg talk_listener.launch.py \
    > "$LOG" 2>&1 || [ $? -eq 124 ]

echo "===== ROS 2 launch log ====="
cat "$LOG"
if grep -q "raw data:" "$LOG" && grep -q "filtered data:" "$LOG"; then
    echo "Test 1: Signal Filtering... PASSED"
else
    echo "Test 1: Signal Filtering... FAILED"
    exit 1
fi