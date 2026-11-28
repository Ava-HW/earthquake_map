#include <Adafruit_NeoPixel.h>
#define LED_PIN 2
#define NUM_LEDS 256  // Change this to the number of LEDs on your board

Adafruit_NeoPixel leds(NUM_LEDS, LED_PIN, NEO_GRB + NEO_KHZ800);

int xy(int x, int y) {   // x = column 0-15 (left to right), y = row 0-15 (bottom to top)
    if (y % 2 == 0) {
        return y * 16 + x;          // even row: left to right
    } else {
        return y * 16 + (15 - x);   // odd row: right to left
    }
}

struct IntPair {
  int first;
  int second;
};

IntPair map_squares[] = {
  {11, 15}, {12, 15}, {14, 15},
  {11, 14}, {12, 14}, {13, 14}, {14, 14},
  {10, 13}, {11, 13}, {12, 13}, {13, 13}, {14, 13}, {15, 13},
  {10, 12}, {11, 12}, {12, 12}, {13, 12}, {14, 12},
  {9, 11}, {10, 11}, {11, 11}, {12, 11}, {13, 11}, {14, 11},
  {8, 10}, {9, 10}, {10, 10}, {11, 10}, {12, 10}, {13, 10},
  {5, 9}, {6, 9}, {7, 9}, {8, 9}, {9, 9}, {10, 9}, {11, 9},
  {3, 8}, {4, 8}, {5, 8}, {6, 8}, {7, 8}, {8, 8}, {9, 8},
  {2, 7}, {3, 7}, {4, 7}, {5, 7}, {6, 7}, {7, 7}, {8, 7},
  {2, 6}, {3, 6}, {4, 6}, {5, 6}, {6, 6}, {7, 6},
  {1, 5}, {2, 5}, {3, 5}, {4, 5}, {5, 5}, {6, 5},
  {1, 4}, {2, 4}, {3, 4}, {4, 4}, {5, 4}, {6, 4},
  {0, 3}, {1, 3}, {2, 3}, {3, 3}, {4, 3}, {5, 3}, {6, 3},
  {0, 2}, {1, 2}, {2, 2}, {3, 2}, {4, 2}, {5, 2}, {6, 2},
  {0, 1}, {1, 1}, {2, 1}, {3, 1}, {4, 1}, {5, 1}, {6, 1}, {7, 1},
  {4, 0}, {5, 0}, {6, 0}
};
const int MAP_COUNT = sizeof(map_squares) / sizeof(map_squares[0]);




void setup() {
    leds.begin();
    leds.setBrightness(128);   // 50% brightness
    leds.clear();

    for (int i = 0; i < MAP_COUNT; i++) {
        leds.setPixelColor(xy(map_squares[i].first, map_squares[i].second), 255, 255, 255);
    }

    leds.show();
}

void loop() {

    
}
