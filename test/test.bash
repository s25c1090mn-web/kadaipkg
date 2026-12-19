#!/bin/bash
# SPDX-FileCopyrightText: 2026 SakuyaFukui
# SPDX-License-Identifier: BSD-3-Clause
set -e
source /opt/ros/jazzy/setup.bash
dir="${1:-$GITHUB_WORKSPACE}"
cd "$dir/ros2_ws"
dir=~
[ "$1" != "" ] && dir="$1"git 
colcon build
source install/setup.bash
#実行
echo "=== Step 2: Running System & Simulating User Response ==="
(sleep 22; ros2 topic pub --wait 10 -1 /medicine_response system_msgs/msg/Response "{response: 1}") > /dev/null &
#タイムアウト
timeout 10 ros2 launch kadaipkg > /tmp/kadaipkg.log2>&1 || [ $? -eq 124 ]
cat /tmp/kadaipkg.log #ログを表示（失敗時の原因調査用）
cat /tmp/kadai.log | grep 'Listen: 10'
# ログの書き込み完了を少し待つ
sleep 2
#判定
LOG=/tmp/kadaipkg.log
#通信成立するか
if grep -qi "status:" $LOG; then echo "Test 1: Node Communication... PASSED"; else echo "Test 1: FAILED"; exit 1; fi