g++ -std=c++20 -O3 -march=native interval.cpp -o interval
./interval 88 7579 > result.csv
cmp result.csv interval.csv
