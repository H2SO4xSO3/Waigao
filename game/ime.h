#pragma once
// WM_CHAR handles normal layout keys. IME compositions are drawn by the HUD.
HIMC initialIME=nullptr;
bool editorAttached=false;

void syncEditor(){
 if(!window||!initialIME)return;
 bool need=editField()!=nullptr;
 if(need==editorAttached)return;
 editorAttached=need;
 if(!need)ImmNotifyIME(initialIME,NI_COMPOSITIONSTR,CPS_CANCEL,0);
 ImmAssociateContext(window,need?initialIME:nullptr);
}
void positionEditor(){
 if(!editorAttached)return;
 static POINT last={-1,-1};
 POINT p=compose::imeAt;if(last.x==p.x&&last.y==p.y)return;
 CANDIDATEFORM pos{};pos.dwStyle=CFS_CANDIDATEPOS;pos.ptCurrentPos=p;
 if(ImmSetCandidateWindow(initialIME,&pos))last=p;
}
void composeIME(HWND hwnd,LPARAM flags){
 auto field=editField();if(!field)return;
 HIMC ctx=ImmGetContext(hwnd);if(!ctx)return;
 auto get=[&](DWORD type){
  wchar_t buf[512];
  LONG bytes=ImmGetCompositionStringW(ctx,type,buf,sizeof buf);
  return bytes>0&&bytes<=LONG(sizeof buf)?wstring(buf,size_t(bytes)/sizeof(wchar_t)):L"";
 };
 if(flags&GCS_RESULTSTR){field->preedit.clear();field->insert(get(GCS_RESULTSTR));}
 if(flags&GCS_COMPSTR)field->preedit=get(GCS_COMPSTR).substr(0,48);
 ImmReleaseContext(hwnd,ctx);
}
