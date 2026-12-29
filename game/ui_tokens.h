#pragma once
// Native UI scale and palette. See DESIGN.md at the project root.
namespace hud::ui {
constexpr u32 paper=0xFFFCF3, white=0xFFFFFF, ink=0x153D4B, deep=0x0C3342, mutedInk=0x506D73,
  sea=0x076F70, teal=0x0D8884, foam=0xDDEFE8, ice=0xEEF4ED, mint=0x89E9CC,
  border=0xC9D9D4, keyEdge=0x91ABA6, rule=0x83ADAC, yellow=0xFFC850, sun=0xF0A528,
  red=0xA23F2A, shadow=0x041F32, water=0x409EAF;
constexpr int tiny=14,label=16,body=18,item=20,lead=22,
  title=36,display=68,startSize=34,regular=400,strong=700;
constexpr auto sans=L"Microsoft YaHei UI", startFont=L"Segoe UI";
constexpr float hair=1,pen=2,bold=3,rSmall=8,rMid=12,rLarge=20,
  unit=4,small=8,related=12,group=16,gap=20,pad=24,inset=32,margin=40,air=48,sectionGap=64,
  compactKey=28,keyHeight=30,keyWidth=36,shortcut=52,iconSmall=16,icon=20,iconLarge=24,emblem=32,
  hit=44,row=52,button=64,grid=32,
  minW=1080,minH=760,idealH=900,idealW=1440,mapMinW=1200,mapMinH=816,
  portraitRatio=1.12f,tallW=728,tallH=1560,tallMenuH=1080,
  edge=32,menuW=336,sideW=544,tilt=116,menuStep=64,menuFoot=548,startY=.844f,startTracking=3,
  pageW=828,pageH=712,helpW=896,helpH=624,optionsStep=52,optionH=48,cap=68,
  sensitivityH=112,resetW=124,thumbR=12,trackH=6,sensValueW=132,
  mapPageW=1152,mapPageH=768,mapTallH=1512,mapTallW=672,chartW=560,chartH=736,mapSide=560,
  spotStep=48,spotHit=46,pinR=16,pinHot=18,pinHit=20,
  hudMapR=80,compassR=13,hudBar=48,hintH=52,marker=12,
  perfW=392,dot=2.4f,bar=6,ring=4,
  brief=9.f,noticeTime=1.8f,fade=.28f,
  glyphBias=-.55f,miniZoom=.85f,mapSpan=468.f;
// Local time panel and the time readout on the walking HUD.
constexpr float timePageH=224,timeRateW=164,timeActionW=136,timeBackW=108,
  timeDigitsW=108,timeBandH=10,timeRowY=96,timeLabelY=126,
  timeDigitAdvance=11,timeColonAdvance=6,timeReadoutW=96;
constexpr u32 nightBlue=0x233D6C,blueHour=0x5479A2,apricot=0xE88451,
  daylightBlue=0x67BCD4,noonGold=0xF4BC55,duskViolet=0x7564A9;
// Title flow, player markers and chat. Sizes below use the same logical pixels.
constexpr float setupW=396,setupH=440,choiceH=92,choiceGap=16,fieldH=64,
  skinChip=68,skinGap=14,skinDisc=29,buttonH=60,setupTitle=44,setupY=100,
  typingWidth=512,chatWrap=464,chatLine=28,chatRow=32,chatPad=12,chatTail=18,
  chatBoxH=46,chatFade=1.6f,chatTime=11.f,chatWidthRatio=.44f,
  tagH=30,tagR=8,tagDot=5,tagPad=10,tagGap=10,tagRise=14,
  playerSpot=7,playerRim=2,tagLine=2.5f,miniLocGap=16,miniLocH=42,
  partyStep=56,partyH=594,partyTitle=56;
constexpr int chatSize=18,tagSize=16,portraitLabel=18;
constexpr u32 playerColor[]={0xFFCF60,0x77EADE,0xFFACB9,0xA5C9FF,0xE7C3FF,0xB0ED83,
                             0xFFB97D,0x8BEBFF,0xEAF779,0xE2AEC3,0xB8B0FF,0x9CFCD1};
constexpr u32 chatGround=0x092738,chatInk=0xFAFCFE,chatNote=0xBFEFEC;
constexpr int minOuterW=800,minOuterH=490;
}
