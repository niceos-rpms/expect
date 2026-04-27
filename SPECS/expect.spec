%{!?tcl_version:  %global tcl_version %(echo 'puts $tcl_version' | tclsh8)}
%{!?tcl_sitearch: %global tcl_sitearch %{_libdir}/tcl%{tcl_version}}
%global majorver 5.45.4

Name:           expect
Version:        5.45.4
Release:        1%{?dist}

Summary:        An automation and testing tool using the Tcl scripting language
Summary(ru):    Инструмент автоматизации и тестирования на языке сценариев Tcl

# RU: Expect распространяется как public domain (NIST Public Domain).
# EN: Expect is distributed as public domain (NIST Public Domain).
License:        NIST-PD
URL:            https://sourceforge.net/projects/expect
Source0:        https://prdownloads.sourceforge.net/expect/expect%{version}.tar.gz

#Patch1000:      https://www.linuxfromscratch.org/patches/lfs/12.2/expect-%{version}-gcc14-1.patch
#Patch1:         0001-Replace-unsafe-fprintf-usage.patch

# RU: Patch0 исправляет права на файл change log.
# EN: Patch0 fixes change log file permissions.
Patch0:         https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.43.0-log_file.patch
# RU: Patch1 исправляет путь установки и pkgIndex.
# EN: Patch1 fixes install location and pkgIndex.
Patch1:         https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.43.0-pkgpath.patch
# RU: Patch2 исправляет мелкую проблему форматирования man-страницы.
# EN: Patch2 fixes a minor man page formatting issue.
Patch2:         https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-man-page.patch
# RU: Patch3 исправляет segfault при сопоставлении символов.
# EN: Patch3 fixes a segfault during matching characters.
Patch3:         https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-match-gt-numchars-segfault.patch
# RU: Patch4 исправляет утечку памяти при использовании -re (SF patches/13).
# EN: Patch4 fixes a memory leak when using -re (SF patches/13).
Patch4:         https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-re-memleak.patch
# RU: Patch5 использует vsnprintf вместо vsprintf для предотвращения переполнения буфера.
# EN: Patch5 uses vsnprintf instead of vsprintf to avoid buffer overflow.
Patch5:         https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-exp-log-buf-overflow.patch
# RU: Patch6 исправляет segfault при сборке Tcl со stubs и использовании Expect из C (rhbz#1091060).
# EN: Patch6 fixes segfaults if Tcl is built with stubs and Expect is used from C (rhbz#1091060).
Patch6:         https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-segfault-with-stubs.patch
# RU: Patch7 исправляет утечку файлового дескриптора (rhbz#1001220).
# EN: Patch7 fixes a leaked file descriptor (rhbz#1001220).
Patch7:         https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-fd-leak.patch
# RU: Patch8 унифицирует usage сообщения (bin/man), добавляет -h.
# EN: Patch8 unifies usage message (binary and man page), adds -h.
Patch8:         https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45.4-unification-of-usage-and-man-page.patch
# RU: Patch9 исправляет проблемы, найденные статическим анализом.
# EN: Patch9 fixes issues detected by static analysis.
Patch9:         https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45.4-covscan-fixes.patch

# RU: Примеры (examples) — патчи.
# EN: Examples patches.
# RU: Patch100 меняет реализацию random().
# EN: Patch100 changes random function.
Patch100:       https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.32.2-random.patch
# RU: Patch101 исправляет bz674184 — mkpasswd иногда падает/срабатывает случайно.
# EN: Patch101 fixes bz674184 - mkpasswd fails randomly.
Patch101:       https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-mkpasswd-dash.patch
# RU: Patch102 сообщает пользователю, что telnet нужен для некоторых примеров.
# EN: Patch102 lets user know that telnet is needed for running some examples.
Patch102:       https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-check-telnet.patch
# RU: Patch103 использует полный путь к su (безопаснее).
# EN: Patch103 uses full path to 'su' (safer).
Patch103:       https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-passmass-su-full-path.patch
# RU: Patch104 rhbz963889 — исправляет неточность в mkpasswd man page.
# EN: Patch104 rhbz963889 - fixes inaccuracy in mkpasswd man page.
Patch104:       https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-mkpasswd-man.patch
# RU: Patch105 исправление для -Werror=format-security.
# EN: Patch105 fix for -Werror=format-security.
Patch105:       https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45-format-security.patch
# RU: Patch106/107 — исправления для C99.
# EN: Patch106/107 - C99 related fixes.
Patch106:       https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-configure-c99.patch
Patch107:       https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-c99.patch
# RU: Patch108 исправляет путь tclsh для example-бинарников (tcl8 compat package не имеет tclsh).
# EN: Patch108 fixes tclsh path for 'example' binaries (tcl8 compat package has no 'tclsh').
Patch108:       https://src.fedoraproject.org/rpms/expect/raw/rawhide/f/expect-5.45.4-tclsh8.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:           NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       tcl
BuildRequires:  tcl-devel

Provides:       expectk = %{version}

%description
Expect is a tool for automating and testing interactive applications. It allows
scripts to interact with programs that normally require a user at a terminal by
waiting for specific output and sending appropriate responses.

%description -l ru
Expect — инструмент для автоматизации и тестирования интерактивных приложений.
Он позволяет писать скрипты, которые взаимодействуют с программами, ожидающими
ввод пользователя в терминале: распознаёт вывод и отправляет нужные ответы.

%package devel
Summary:        Development files for the expect package
Summary(ru):    Файлы для разработки для пакета expect
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains header files and other development resources for
building software that uses Expect.

%description -l ru -n %{name}-devel
Подпакет содержит заголовочные файлы и другие ресурсы, необходимые для сборки
ПО, использующего Expect.

%package -n expectk
Summary:        A program-script interaction and testing utility
Summary(ru):    Утилиты для взаимодействия со скриптами и тестирования (на базе Expect)
Requires:       expect = %{version}-%{release}

%description -n expectk
Expect is a Tcl application for automating and testing interactive applications
such as telnet, ftp, passwd, fsck, rlogin, tip, and others. Expect makes it easy
for a script to control another program and interact with it.

This package originally contained expectk and some scripts that used it. As
expectk was removed from the upstream tarball in expect-5.45, this package now
contains just these scripts. Please use tclsh with "package require Tk" and
"package require Expect" instead of expectk.

%description -l ru -n expectk
Expect — Tcl-приложение для автоматизации и тестирования интерактивных программ
(например telnet, ftp, passwd, fsck, rlogin, tip и т. п.). Expect упрощает
управление внешними программами из скрипта и взаимодействие с ними.

Изначально пакет содержал expectk и скрипты, которые его использовали. Начиная с
expect-5.45, expectk был удалён из upstream tarball; теперь подпакет содержит
только соответствующие скрипты. Вместо expectk используйте tclsh с командами
"package require Tk" и "package require Expect".

%prep
%setup -q -n %{name}%{version}

# RU: Макрос %patch в некоторых окружениях имеет fuzz=0 и может падать; применяем патчи вручную.
# EN: In some environments %patch uses fuzz=0 and may fail; apply patches explicitly.
%setup -q -n expect%{version}
%patch -P0   -p1 -b .log_file
%patch -P1   -p1 -b .pkgpath
%patch -P2   -p1 -b .man-page
%patch -P3   -p1 -b .match-gt-numchars-segfault
%patch -P4   -p1 -b .re-memleak
%patch -P5   -p1 -b .exp-log-buf-overflow
%patch -P6   -p1 -b .segfault-with-stubs
%patch -P7   -p1 -b .fd-leak
%patch -P8   -p1 -b .unification-of-usage-and-man-page
%patch -P9   -p1 -b .covscan-fixes

# RU: Исправления для examples.
# EN: Fixes for examples.
%patch -P100 -p1 -b .random
%patch -P101 -p1 -b .mkpasswd-dash
%patch -P102 -p1 -b .check-telnet
%patch -P103 -p1 -b .passmass-su-full-path
%patch -P104 -p1 -b .mkpasswd-man
%patch -P105 -p0 -b .format-security
%patch -P106 -p1 -b .configure-c99
%patch -P107 -p1
%patch -P108 -p1 -b .tclsh

# RU: -pkgpath.patch трогает configure.in, пересобираем autotools.
# EN: -pkgpath.patch touches configure.in, rebuild autotools.
aclocal
autoconf
( cd testsuite
  autoconf -I.. )

%build
export CFLAGS="$RPM_OPT_FLAGS -std=gnu17"

%configure \
    --prefix=/usr \
    --with-tcl=/usr/lib \
    --enable-shared \
    --disable-rpath \
    --mandir=/usr/share/man \
    --with-tclinclude=/usr/include

%make_build

%install
rm -rf %{buildroot}
make install DESTDIR=%{buildroot}

# RU: Переносим shared library из каталога расширений Tcl в системный libdir.
# EN: Move the shared library from Tcl extension directory into the system libdir.
mv %{buildroot}/usr/lib/tcl8.6/expect%{version}/libexpect%{version}.so %{buildroot}%{_libdir}

# RU: Для линковки через -lexpect.
# EN: For linking with -lexpect.
ln -s libexpect%{majorver}.so %{buildroot}%{_libdir}/libexpect.so

# RU: Удаляем cryptdir/decryptdir — в Linux нет команды crypt (bug 6668).
# EN: Remove cryptdir/decryptdir as Linux has no crypt command (bug 6668).
rm -f %{buildroot}%{_bindir}/{cryptdir,decryptdir}
rm -f %{buildroot}%{_mandir}/man1/{cryptdir,decryptdir}.1*
rm -f %{buildroot}%{_bindir}/autopasswd

# RU: Переименовываем mkpasswd, чтобы избежать конфликта с вариантом из пакета whois (bug 1649456).
# EN: Rename mkpasswd to avoid collision with whois package variant (bug 1649456).
mv %{buildroot}%{_bindir}/mkpasswd %{buildroot}%{_bindir}/mkpasswd-expect
mv %{buildroot}%{_mandir}/man1/mkpasswd.1 %{buildroot}%{_mandir}/man1/mkpasswd-expect.1
sed -i 's/mkpasswd/mkpasswd-expect/g;s/MKPASSWD/MKPASSWD-EXPECT/g' %{buildroot}%{_mandir}/man1/mkpasswd-expect.1
sed -i 's/mkpasswd/mkpasswd-expect/g' %{buildroot}%{_bindir}/mkpasswd-expect

%if 0%{?with_check}
%check
make %{?_smp_mflags} test
%endif

%files
%doc FAQ HISTORY NEWS README
%{_bindir}/expect
%{_bindir}/autoexpect
%{_bindir}/dislocate
%{_bindir}/ftp-rfc
%{_bindir}/kibitz
%{_bindir}/lpunlock
%{_bindir}/mkpasswd-expect
%{_bindir}/passmass
%{_bindir}/rftp
%{_bindir}/rlogin-cwd
%{_bindir}/timed-read
%{_bindir}/timed-run
%{_bindir}/unbuffer
%{_bindir}/weather
%{_bindir}/xkibitz
%{_libdir}/tcl8.6/expect5.45.4/pkgIndex.tcl
%{_libdir}/libexpect%{version}.so
%{_mandir}/man1/autoexpect.1.gz
%{_mandir}/man1/dislocate.1.gz
%{_mandir}/man1/expect.1.gz
%{_mandir}/man1/kibitz.1.gz
%{_mandir}/man1/mkpasswd-expect.1.gz
%{_mandir}/man1/passmass.1.gz
%{_mandir}/man1/unbuffer.1.gz
%{_mandir}/man1/xkibitz.1.gz

%files -n expectk
%{_bindir}/multixterm
%{_bindir}/tknewsbiff
%{_bindir}/tkpasswd
%{_bindir}/xpstat
%{_mandir}/man1/multixterm.1*
%{_mandir}/man1/tknewsbiff.1*

%files devel
%{_libdir}/libexpect.so
%{_mandir}/man3/libexpect.3*
%{_includedir}/*

%changelog
* Tue Jan 07 2025 NiceOS Team <niceos@ncsgp.ru> - 5.45.4-1
- Initial build for NICE OS
  Первая сборка для НАЙС.ОС
