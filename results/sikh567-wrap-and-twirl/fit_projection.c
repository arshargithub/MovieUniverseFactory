#include <math.h>
#include <stdint.h>
/* Rasterize orthographic depth and a persistent source-triangle identifier. */
void project(const double *points, const int32_t *faces, int count, int offset,
             float *depth, int32_t *ids, int width, int height) {
    for (int face=0; face<count; ++face) {
        const double *a=points+3*faces[3*face], *b=points+3*faces[3*face+1], *c=points+3*faces[3*face+2];
        double ax=b[0]-a[0], ay=b[1]-a[1], bx=c[0]-a[0], by=c[1]-a[1], det=ax*by-ay*bx;
        if (fabs(det)<1.e-8) continue;
        int left=fmax(0,floor(fmin(a[0],fmin(b[0],c[0])))), right=fmin(width-1,ceil(fmax(a[0],fmax(b[0],c[0]))));
        int top=fmax(0,floor(fmin(a[1],fmin(b[1],c[1])))), bot=fmin(height-1,ceil(fmax(a[1],fmax(b[1],c[1]))));
        for (int y=top;y<=bot;++y) for(int x=left;x<=right;++x) {
            double xx=x+.5-a[0], yy=y+.5-a[1], u=(xx*by-yy*bx)/det, v=(ax*yy-ay*xx)/det;
            if (u<0 || v<0 || u+v>1) continue;
            float z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]); int at=y*width+x;
            if(z>depth[at]) {depth[at]=z;ids[at]=offset<0?offset:offset+face;}
        }
    }
}
