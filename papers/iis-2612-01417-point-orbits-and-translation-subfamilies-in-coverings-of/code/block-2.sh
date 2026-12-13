gap -q -A lifts.g
g++ -std=c++20 -O3 -march=native search.cpp -o search
./search < lifts.in
g++ -std=c++20 -O3 -march=native translations.cpp -o translations
./translations < prices.txt
