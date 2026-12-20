#ifdef NDEBUG
#undef NDEBUG
#endif
#include <windows.h>
#include <stdio.h>
#include <assert.h>
#include <SDL.h>
#undef main
enum {ACT_COIN1=0,ACT_START1=1,ACT_COIN2=6,ACT_START2=7};
static struct {int bind[11];} st;
#define settings() (&st)
#define host_solo_player() 0
#define settings_binding_name(a,b,c) ((b)[0]=0)
#include "hotd4_controls.h"
int main(void){
 // Never use a real settings folder, even when run manually.
 char tmp[MAX_PATH],dir[MAX_PATH],profile[MAX_PATH+40];
 assert(GetTempPathA(MAX_PATH,tmp));
 assert(GetTempFileNameA(tmp,"h4t",0,dir));
 assert(DeleteFileA(dir)&&CreateDirectoryA(dir,NULL));
 assert(!_putenv_s("HOTD4_SETTINGS_DIR",dir));
 snprintf(profile,sizeof profile,"%s/controls-profile.txt",dir);
 FILE *f=fopen(profile,"wb");assert(f);
 fputs("HOTD4-CONTROLS-1\ncoin1 53\nstart1 49\nstart2 50\nfiremode 115\nkb2_down 115\n",f);
 assert(!fclose(f));
 hc_init();
 assert(hc_custom&&hc_get(0)==53&&hc_get(1)==49&&hc_get(7)==50);
 assert(hc_set(0,49)==-3&&hc_set(1,50)==-3);
 assert(st.bind[0]==49&&st.bind[1]==50&&st.bind[7]==53);
 hc_loaded=0;hc_init();
 assert(hc_get(0)==49&&hc_get(1)==50&&hc_get(7)==53);
 assert(hc_set(2,49)>0&&hc_get(2)==-1);
 assert(hc_set(0,'s')>0&&hc_get(0)==49);
 strcpy(hc_path,"?:/missing/file");
 assert(hc_set(0,50)==-2&&hc_get(0)==49&&hc_get(1)==50);
 SDL_Event e={0};
 for(int i=0;i<10;i++)for(int j=0;j<2;j++){
  e.type=j?SDL_KEYUP:SDL_KEYDOWN;e.key.keysym.scancode=SDL_SCANCODE_1+i;
  e.key.keysym.sym='!';hc_number_row(&e);assert(e.key.keysym.sym=='0'+(i+1)%10);
 }
 e.key.keysym.scancode=SDL_SCANCODE_KP_1;e.key.keysym.sym=SDLK_KP_1;
 hc_number_row(&e);assert(e.key.keysym.sym==SDLK_KP_1);
 assert(DeleteFileA(profile)&&RemoveDirectoryA(dir));
 puts("PASS pause swaps, reload, conflicts, failed write rollback and digit layouts");
}
