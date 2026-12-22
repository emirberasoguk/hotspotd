#
# spec file for package hotspotd
#
# Builds the same layout as the Makefile: the Python modules under
# %%{_prefix}/lib/hotspotd and a tiny launcher on PATH that points
# PYTHONPATH at them. hotspotd has no build step and no runtime
# dependencies beyond the Python standard library; the hotspot itself
# needs hostapd/dnsmasq/iw at run time, which `hotspotd doctor` checks
# for and reports, so they are recommended rather than required.
#

Name:           hotspotd
Version:        0.1.0
Release:        0
Summary:        A WiFi access point manager for Linux that tells you why it cannot start
License:        MIT
URL:            https://github.com/emirberasoguk/hotspotd
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  make
BuildRequires:  python3 >= 3.9
%{?systemd_ordering}
%if 0%{?suse_version}
BuildRequires:  systemd-rpm-macros
%else
%{?systemd_requires}
%endif

Requires:       python3 >= 3.9
Requires:       iproute2
Recommends:     hostapd
Recommends:     dnsmasq
Recommends:     iw

%description
hotspotd turns a wireless interface into an access point with hostapd and
dnsmasq. Unlike most wrappers it inspects the system first -- interface
capabilities, rfkill, regulatory domain, conflicting services -- and when it
refuses to start it says exactly which check failed and how to fix it. It has
no runtime Python dependencies on purpose, so it keeps working on a machine
whose network is down.

%prep
%autosetup

%build
# nothing to build: pure Python, installed by copying files into place.

%install
%make_install PREFIX=%{_prefix} SYSTEMDDIR=%{_unitdir} \
    BASHCOMPDIR=%{_datadir}/bash-completion/completions \
    ZSHCOMPDIR=%{_datadir}/zsh/site-functions

%pre
%if 0%{?suse_version}
%service_add_pre hotspotd.service
%endif

%post
%if 0%{?suse_version}
%service_add_post hotspotd.service
%else
%systemd_post hotspotd.service
%endif

%preun
%if 0%{?suse_version}
%service_del_preun hotspotd.service
%else
%systemd_preun hotspotd.service
%endif

%postun
%if 0%{?suse_version}
%service_del_postun hotspotd.service
%else
%systemd_postun_with_restart hotspotd.service
%endif

%files
%license LICENSE
%doc README.md CHANGELOG.md
%{_bindir}/hotspotd
%dir %{_prefix}/lib/hotspotd
%dir %{_prefix}/lib/hotspotd/hotspotd
%{_prefix}/lib/hotspotd/hotspotd/*.py
%{_unitdir}/hotspotd.service
%{_mandir}/man8/hotspotd.8*
%{_datadir}/bash-completion/completions/hotspotd
%{_datadir}/zsh/site-functions/_hotspotd

%changelog
