#!/bin/bash
# SPDX-FileCopyrightText: 2026 SakuyaFukui
# SPDX-License-Identifier: BSD-3-Clause
set -e
source /opt/ros/jazzy/setup.bash
dir="${1:-$GITHUB_WORKSPACE}"
cd "$dir/ros2_ws" 
colcon build
source install/setup.bash
ros2 launch kadaipkg talk_listener.launch.py
echo "===== launch source ====="
find src/kadaipkg -maxdepth 3 -type f | sort
echo "===== installed launch ====="
find install/kadaipkg/share/kadaipkg -maxdepth 3 -type f | sort

echo "===== setup.py glob ====="
cd src/kadaipkg
python3 -c "from glob import glob; print(glob('launch/*.launch.py'))"
cd ../..
#実行

#タイムアウト
timeout 10 ros2 launch kadaipkg talk_listener.launch.py> /tmp/kadaipkg.log2>&1 || [ $? -eq 124 ]
cat /tmp/kadaipkg.log #ログを表示（失敗時の原因調査用）
cat /tmp/kadai.log | grep 'Listen: 10'
# ログの書き込み完了を少し待つ
sleep 2
#判定
LOG=/tmp/kadaipkg.log
#通信成立するか
if grep -qi "status:" $LOG; then echo "Test 1: Node Communication... PASSED"; else echo "Test 1: FAILED"; exit 1; fi