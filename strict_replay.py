#!/usr/bin/env python3
"""Strict-cut audit of the primary C++ replay; also prints tied early profiles."""
from pathlib import Path
import subprocess, tempfile
from refine import CPP
cpp=CPP.replace('if(ub<=LB){++cut[d]', 'if(ub<LB){++cut[d]')
cpp=cpp.replace('if(d==15){++keep[d];', 'if(d==15){if(ub==LB){std::cout<<"TIE early left";for(int i=1;i<=d;i++)std::cout<<\' \'<<l[i];std::cout<<std::endl;}++keep[d];')
with tempfile.TemporaryDirectory() as td:
    src=Path(td)/'strict.cpp'; exe=Path(td)/'strict'
    src.write_text(cpp)
    subprocess.run(['g++','-O3','-std=c++17',str(src),'-o',str(exe)],check=True)
    subprocess.run([str(exe),'15','0','0'],check=True)
