Summary:	Przemek's Info Viewer - a (much) better info
Name:		pinfo
Version:	0.6.13
Release:	1
Group:		Development/Other
License:	GPLv2
Url:		https://github.com/baszoetekouw/pinfo
Source0:	https://github.com/baszoetekouw/pinfo/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Patch0:		pinfo-0.6.10-lzma-xz-lzip-zstd.patch
Patch1:		pinfo-0.6.10-clang.patch
Patch2:		pinfo-0.6.13-werror.patch
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	autoconf
BuildRequires:	texinfo
BuildRequires:	gettext-devel
BuildRequires:	pkgconfig(ncurses)

%description
Hypertext info file viewer. User interface similar to lynx.
It is based on ncurses. It can handle now as well info
pages as man pages. Regexp searching included.

%prep
%autosetup -p1
./autogen.sh --no-configure

%build
%configure 
%make
%make -C po

%install
%makeinstall_std

%find_lang %{name}

ln -s pinfo %{buildroot}%{_bindir}/pman

%files -f %{name}.lang
%doc AUTHORS NEWS README.md TECHSTUFF
%config(noreplace) %{_sysconfdir}/pinforc
%{_bindir}/*
%{_mandir}/*/*
%{_infodir}/*

