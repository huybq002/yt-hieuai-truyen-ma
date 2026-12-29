#!/bin/bash
# Nâng vùng tối ở những góc máy bị soi là "quá tối" (dưới 7/100), không phải dựng lại đoạn.
# Chạy trong thư mục này, sau khi dựng và trước khi ghép. Chạy lại không sao: đoạn đã nâng thì bỏ qua.
cd "$(dirname "$0")" || exit 1
C="curves=all='0/0 0.04/0.09 0.12/0.22 0.3/0.40 0.65/0.69 1/1'"
while read -r so khoang; do
  d=doan-$so
  [ -f "$d/ra/hinh.mp4" ] || { echo "chưa dựng $d"; continue; }
  [ -f "$d/ra/da_sang" ] && [ ! "$d/ra/hinh.mp4" -nt "$d/ra/da_sang" ] && { echo "giữ $d"; continue; }
  bat=""
  for k in $khoang; do bat="${bat:+$bat+}between(t,${k%-*},${k#*-}-0.02)"; done
  ffmpeg -nostdin -y -v error -i "$d/ra/hinh.mp4" \
    -vf "scale=in_color_matrix=bt709,format=gbrp,$C:enable='$bat',scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" \
    -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
    "$d/ra/hinh_sang.mp4" || { echo "LOI $d"; continue; }
  mv "$d/ra/hinh_sang.mp4" "$d/ra/hinh.mp4"
  [ -f "$d/ra/chot.wav" ] && ffmpeg -nostdin -y -v error -i "$d/ra/hinh.mp4" -i "$d/ra/chot.wav" -map 0:v -map 1:a \
    -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest "$d/$d.mp4"
  touch "$d/ra/da_sang"
  echo "sáng $d"
done <<'DS'
14 0-9.5
36 0-5.37
37 11.2-15.93
41 15.4-16.2 26.07-28.67
42 16.43-22.23
46 3.9-5.73
47 9.47-15.07
50 9.67-12.6
56 9.27-13.33
66 7.33-10.13
67 0-3.6 11.93-16.53
61 7.33-17.07
68 5.17-7.1 11.23-12.7
76 5.5-10.7 21.23-30.87
77 0-11.77
84 15.23-19.37
DS
