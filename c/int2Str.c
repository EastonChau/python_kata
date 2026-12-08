#include <stdlib.h>
#include <stdio.h>

char *number_to_string(int number) {
  int len = snprintf(NULL, 0, "%d", number) + 1;

  char *noStr = malloc(len);       
  sprintf(noStr, "%d", number);
  
  return noStr;
}
