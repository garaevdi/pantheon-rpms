%global _description %{expand:
Granite is a companion library for GTK and GLib. Among other things, it
provides complex widgets and convenience functions designed for use in
apps built for elementary OS.}

%global commit      f45daff06113db62feaf9db1bddba27a1f736d74
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global gitdate     20261230

Name:           granite-9
Version:        9.0.0^%{gitdate}.git%{shortcommit}
Release:        %autorelease
Summary:        Extend GTK with common widgets and utilities
License:        LGPL-3.0-or-later AND LGPL-2.1-or-later AND GPL-2.0-or-later AND GPL-3.0-or-later

URL:            https://github.com/elementary/granite
Source:         %{url}/archive/%{commit}/granite-%{shortcommit}.tar.gz

BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  libappstream-glib
BuildRequires:  meson >= 0.57.0
BuildRequires:  sassc
BuildRequires:  vala >= 0.48.2

BuildRequires:  pkgconfig(gee-0.8)
BuildRequires:  pkgconfig(glib-2.0) >= 2.50
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(gtk4) >= 4.20
BuildRequires:  pkgconfig(shumate-1.0)

Suggests:       elementary-icon-theme

%description %{_description}


%package        devel
Summary:        Granite Toolkit (development headers)

Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       hicolor-icon-theme

%description    devel %{_description}

This package contains the development headers.


%prep
%autosetup -n granite-%{commit} -p1


%conf
%meson


%build
%meson_build


%install
%meson_install

%find_lang granite-9

# remove the specified stock icon from appdata (invalid for desktop components)
sed -i '/icon type="stock"/d' %{buildroot}/%{_datadir}/metainfo/granite-9.metainfo.xml


%check
desktop-file-validate \
    %{buildroot}/%{_datadir}/applications/io.elementary.granite-9.demo.desktop

appstream-util validate-relax --nonet \
    %{buildroot}/%{_metainfodir}/%{name}.metainfo.xml


%files -f granite-9.lang
%license COPYING
%doc README.md

%{_libdir}/libgranite-9.so.9
%{_libdir}/libgranite-9.so.9.*
%{_libdir}/girepository-1.0/Granite-9.0.typelib

%{_datadir}/icons/Granite/*
%{_datadir}/themes/Granite/*

%{_metainfodir}/%{name}.metainfo.xml

%files devel
%{_bindir}/granite-9-demo

%{_libdir}/libgranite-9.so
%{_libdir}/pkgconfig/granite-9.pc

%{_includedir}/granite-9/

%{_datadir}/applications/io.elementary.granite-9.demo.desktop
%{_datadir}/icons/hicolor/*/apps/io.elementary.granite-9.svg
%{_datadir}/gir-1.0/Granite-9.0.gir
%{_datadir}/vala/vapi/granite-9.deps
%{_datadir}/vala/vapi/granite-9.vapi


%changelog
%autochangelog
