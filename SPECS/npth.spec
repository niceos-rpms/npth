%bcond_with 32bit

Name:           npth
Version:        1.8
Release:        1%{?dist}
Summary:        nPth - a tiny replacement for GNU Pth
Summary(ru):    nPth — небольшая библиотека для создания многопоточных приложений

License:        LGPL-2.1-or-later
URL:            https://github.com/gpg/npth
Source0:        https://www.gnupg.org/ftp/gcrypt/npth/npth-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
nPth is a tiny library to provide a non-preemptive threading API. It is a replacement for
GNU Pth and is often used by GnuPG and related tools.

%description -l ru
nPth — небольшая библиотека, предоставляющая API кооперативной (непревентивной)
многопоточности. Она служит заменой GNU Pth и часто используется в GnuPG и связанных
инструментах.

%package devel
Summary:        Development files for the npth library
Summary(ru):    Файлы для разработки с библиотекой npth
Requires:       %{name} = %{version}

%description -n %{name}-devel
The %{name}-devel package contains header files and development libraries required to
build applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы и библиотеки разработки, необходимые
для сборки приложений, использующих %{name}.

%if %{with 32bit}
%package_32bit
%endif

%prep
%setup -q

%build
mkdir -pv build64
pushd build64
%configure64 --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

find %{buildroot}%{_libdir} -name '*.la' -delete

%check
make -k check

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%attr(0755,root,root) %{_libdir}/libnpth.so.*

%files -n %{name}-devel
%defattr(-,root,root)
%{_includedir}/npth.h
%{_libdir}/libnpth.so
%{_libdir}/pkgconfig/npth.pc
%{_datadir}/aclocal/npth.m4

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 1.8-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
