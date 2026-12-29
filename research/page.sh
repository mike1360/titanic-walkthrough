#!/bin/zsh
# page.sh <scan page> [more pages]: pages of The Shipbuilder, June 1911 (public domain scan, Internet Archive) to research/pages/NNN.jpg, 2400 px wide. Add "full" first for full size.
cd "$(dirname "$0")"; mkdir -p pages; W=2400; [ "$1" = full ] && { W=9999; shift; }
for n in "$@"; do f=$(printf %04d $n); o=pages/$n.jpg; [ $W = 9999 ] && o=pages/${n}_full.jpg; [ -s $o ] && { echo $o; continue; }
curl -s -L -m 180 -A "historic-interior-research/0.1" "https://archive.org/download/the_shipbuilder_special_numbers_images_201909/the_shipbuilder_special_numbers_jp2.zip/the_shipbuilder_special_numbers_jp2%2Fthe_shipbuilder_special_numbers_$f.jp2" -o pages/$n.jp2
if [ $W = 9999 ]; then sips -s format jpeg pages/$n.jp2 --out $o >/dev/null; else sips -s format jpeg --resampleWidth $W pages/$n.jp2 --out $o >/dev/null; fi; rm -f pages/$n.jp2; echo $o; done
