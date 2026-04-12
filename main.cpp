#include<stdio.h> // look im so quirky i don't use cout
#include<string>
#include<ctime>
#include<cstdlib>

int fightClub();
char const* funcVandergriff();


int main() { 
  printf("Welcome to your pull request homework!\n");

  
  int winner = fightClub();

  printf("STUDENT NUMBER %d IS THE WINNER OF FIGHT CLUB\n", winner);

  // thank you c++11 for not taking a string
  // and taking a disgusting char const*
  char const* coolestAnimal = funcVandergriff();
  printf("9 + 10 is ", funcCogan(), " right?");
  printf("%s are the coolest animal. \n\n",  coolestAnimal);

  funcFenton();

  return 0;
} 

int fightClub() {
  srand(time(0));
  printf("Rule 1 of fight club is to NOT talk about fight club");
  // i think there's like 20 of us in the class

}

char const* funcVandergriff() { 
  return "horse";
}
void funcFenton() {
  srand(time(0));
  bool chance = (rand() % 2) != 0;

  if(chance)
    printf("Congrats! You get to sleep with a cold pillow tonight.\n");
  else
    printf("I am rapidly approaching your location. Run.\n");
}

int funcCogan()
{
  return 9 + 10;
}
