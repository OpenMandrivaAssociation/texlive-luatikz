%global tl_name luatikz
%global tl_revision 73087

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.12.0
Release:	%{tl_revision}.1
Summary:	A 2D graphics library to draw TikZ graphics using the Lua programming language
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/luatikz
License:	lppl1.3c mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luatikz.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luatikz.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a comfort graphics library to work with graphic
objects as immutables in the Lua programming language. It writes code
for the TikZ package. It overloads operators, so you can use standard
math expressions to work with graphical objects. There probably isn't
anything that couldn't been done just as well with pgfmath and TikZ
directly. However, if a graphic gets more complicated, Lua may just be
easier to work with as base.

