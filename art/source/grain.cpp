#include <cmath>
#include <algorithm>
#include <cstdio>
using namespace std;
const int W=3300,H=2430;
struct pix { unsigned char b[4]; } image[H][W], out[H][W];
float random2(unsigned i,unsigned j){
    unsigned a=i*882167911u+j*17549719u;
    a = (a ^ a>>16)*0x7feb352du;
    a = (a ^ a>>15)*0x846ca68bu;
    a ^= a>>16;
    return a*(1.f/2147483648.f)-1;
}
float m(float l,float h,float f){return l+(h-l)*f;}
float N(float x,float y,float d,int s){
    x=x/d+111; y=y/d+111;
    int i=x,j=y;
    float a=x-i,b=y-j;
    a=a*a*(3-2*a); b=b*b*(3-2*b);
    i+=s*73145;
    return m(m(random2(i,j),random2(i+1,j),a),m(random2(i,j+1),random2(i+1,j+1),a),b);
}
float warp(float x,float y,int s) {
    return 1.55f*N(x,y,100,s)+1.05f*N(x,y,25,s+1)+.60f*N(x,y,7,s+2)+.42f*N(x,y,2.4,s+3);
}
int main() {
    fread(image,sizeof(image),1,fopen("/tmp/opencode/etch.raw","rb"));
    for(int y=6;y<H-6;y++)for(int x=6;x<W-6;x++){
        float a=x+warp(x,y,1),b=y+warp(x,y,6);
        int i=a,j=b;
        float l[4];
        for(int k=0;k<4;k++){
            l[k]=m(m(image[j][i].b[k],image[j][i+1].b[k],a-i),m(image[j+1][i].b[k],image[j+1][i+1].b[k],a-i),b-j);
        }
        if(l[3]<1)continue;
        float g=N(x,y,3.4,11)*17+N(x,y,9,12)*8+N(x,y,30,13)*5+N(x,y,83,14)*8+random2(x,y)*17;
        float c=l[1]/l[3];
        float grain=(g-4)*(.37+min(1.f,c*1.5f)*.66);
        float dust=N(x,y,2.41,15)+.24*N(x,y,5.31,16);
        if(dust<-.89 && c>.5)grain-=53;
        if(dust>.91 && c<.42)grain+=39;
        for(int k=0;k<3;k++){
            float u=l[k]*255/l[3];
            u=(u-54)*1.028+54+grain;
            if(k==2)u+=4;
            if(k==0)u-=2;
            out[y][x].b[k]=clamp(roundf(u),0.f,255.f);
        }
        out[y][x].b[3]=roundf(l[3]);
    }
    fwrite(out,sizeof(out),1,fopen("/tmp/opencode/study.raw","wb"));
}
