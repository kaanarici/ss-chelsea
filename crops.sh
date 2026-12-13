set -eu
work=$(mktemp -d)
pdftoppm -scale-to 1800 -png "$1" "$work/report"
pdftoppm -f 19 -l 19 -singlefile -scale-to 1500 -png "$2" "$work/lloyd"
crop() {
    magick "$work/$1.png" -crop "$2" +repage "figures/$3.png"
}
crop report-1 404x162+140+1396 ship
crop report-1 409x114+532+241 engine
crop report-1 410x350+534+753 course
crop report-2 405x108+170+858 tide
crop report-3 415x239+634+324 crew
crop lloyd 820x142+180+162 return
printf 'Full page renders: %s\n' "$work"
