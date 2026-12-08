#include <stdbool.h>

bool better_than_average(const int class_points[/* class_size */], int class_size, int your_points) {
    int sum = 0; for (int i = 0; i < class_size; i++) sum += class_points[i];
    double avg = sum/class_size;
    
    return your_points > avg;
}