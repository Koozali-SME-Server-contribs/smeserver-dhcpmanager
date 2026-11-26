%define name smeserver-dhcpmanager
%define version 2.0.4
%define release 34

Summary: provide a dhcp panel in the server-manager for The SME Server
Name: %{name}
Version: %{version}
Release: %{release}%{?dist}
Source: %{name}-%{version}.tar.xz
License: GNU GPL version 2
URL: http://www.contribs.org
Group: SMEserver/addon
BuildRoot: %{_tmppath}/%{name}-buildroot
#PreAdd in po files: %{_prefix}
BuildArchitectures: noarch
BuildRequires: smeserver-devtools
BuildRequires: gettext

Requires: smeserver-release >= 9.0
Requires: smeserver-base >= 5.8.0-93
Requires: net-tools
Requires: nmap >= 2:6.25
AutoReqProv: no


%description
Implementation of some feature arround dhcp clients like : wol, cleaning dhcpd.leases, Scan of your network etc//

%changelog
* Thu Nov 26 2026 Brian Read <brianr@koozali.org> 2.0.4-34.sme
- Add in po files [SME: 13867]

* Wed May 13 2026 Jean-Philippe Pialasse <jpp@koozali.org> 2.0.4-33.sme
- remove old manager panel

* Wed Feb 04 2026 Brian Read <brianr@koozali.org> 2.0.4-32.sme
- Take out debug line which causes Use of uninitialized value [SME: 13411]
- Move go back button to top with other buttons [SME: 13411]
- Fix scan so that it does a better job of extracting netowerk name [SME: 13411]

* Sun Feb 01 2026 Brian Read <brianr@koozali.org> 2.0.4-31.sme
- Failed to update controller file [SME: 13411]

* Fri Jan 30 2026 Brian Read <brianr@koozali.org> 2.0.4-30.sme
- Get scan working with and without checking active ips [SME: 13411]
- Recast access to the scans using buttons [SME: 13411]

* Wed Jan 28 2026 Brian Read <brianr@koozali.org> 2.0.4-29.sme
- Remove colspan in header fdor lease table (not needed anyway [SME: 13410]
- Fix up various uninitialised vars errors in controller [SME: 13410]

* Tue Oct 07 2025 Brian Read <brianr@koozali.org> 2.0.4-28.sme
- Apply change from startform to start_form and endform to end_form to CGI panels [SME: 12775-87]

* Sun Oct 05 2025 Brian Read <brianr@koozali.org> 2.0.4-27.sme
- Add UTF8 and avoid potential DB caching problems [SME: 13209]

* Sat Oct 04 2025 Brian Read <brianr@koozali.org> 2.0.4-26.sme
- Delete en.pm and create .lex file if needed [SME: 13214]

* Sat Oct 04 2025 Brian Read <brianr@koozali.org> 2.0.4-25.sme
- Remove smanager-refresh from spec file [SME: 13212]

* Sat Sep 27 2025 Brian Read <brianr@koozali.org> 2.0.4-24.sme
- Fix crash in network scan [SME: 13180]
- Remove spinners as no longer necessary [SME: 13189]

* Wed Sep 24 2025 Brian Read <brianr@koozali.org> 2.0.4-23.sme
- Sort out archive on git stopping local archive update [SME: 13171]

* Wed Sep 24 2025 Brian Read <brianr@koozali.org> 2.0.4-22.sme
- Re-build - koji missed gitea update [SME: 13171]

* Tue Sep 23 2025 Brian Read <brianr@koozali.org> 2.0.4-21.sme
- Change $config to config in layout file(s) [SME: 13171]

* Sun Sep 08 2024 Add in po files-e-smith-pkg.sh by Trevor Batley <trevor@batley.id.au> 2.0.4-20.sme
- Fix e-smith references in smeserver-dhcpmanager [SME: 12732]

* Sat Sep 07 2024 cvs2git.sh aka Brian Read <brianr@koozali.org> 2.0.4-19.sme
- Roll up patches and move to git repo [SME: 12338]

* Sat Sep 07 2024 BogusDateBot
- Eliminated rpmbuild "bogus date" warnings due to inconsistent weekday,
  by assuming the date is correct and changing the weekday.

* Thu Sep 05 2024 Terry Fage <terry@fage.id.au> 2.0.4-18.sme
- apply locale 2024-09-05.patch

* Fri Mar 01 2024 Brian Read <brianr@koozali.org> 2.0.4-17.sme
- Edit Menu entry to conform to new arrangements [SME: 12493]


* Wed Feb 07 2024 Brian Read <brianr@koozali.org> 2.0.4-16.sme
- Fix JS error on load and typo in table class name [SME: 12468]

* Sat Dec 30 2023 Brian Read <brianr@koozali.org> 2.0.4-15.sme
- Add more Add in po fileses for SM2 panels [SME:11850]
- Add in Network scan page

* Tue Dec 19 2023 Brian Read <brianr@koozali.org> 2.0.4-14.sme
- More Add in po fileses for SM2 panels [SME:11850]
- Remove Winpopup facility (no longer supported by Windose)
- Show Leases page

* Tue Jan 18 2022 Brian Read <brianr@bjsystems.co.uk> 2.0.4-13.sme
- Add panels for SM2 [SME: 11850]
- Initial panel with DHCP parameters

* Sun Aug 22 2021 Terry Fage <terry.fage@gmail.com> 2.0.4-12.sme
- apply locale 2021-08-22 patch

* Tue Mar 30 2021 Jean-Philippe Pialasse <tests@pialasse.com> 2.0.4-11.sme
- removing tmeplate custom, merged with core [SME: 11506]
- adding third DNS entry [SME: 11506]

* Wed Mar 24 2021 Brian Read <brianr@bjsystems.co.uk> 2.0.4-10.sme
- Add Update event to createlinks [SME: 11029]

* Wed Mar 24 2021 BogusDateBot
- Eliminated rpmbuild "bogus date" warnings due to inconsistent weekday,
  by assuming the date is correct and changing the weekday.

* Mon Oct 12 2020 Brian Read <brianr@bjsystems.co.uk> 2.0.4-9.sme
- Import to SME10 tree - [SME: 11029 ]

* Sat Dec 02 2017 SME Translation Server <translations@contribs.org> 2.0.4-8.sme
- apply locale 2017-12-02 patch

* Sat Mar 25 2017 Jean-Philipe Pialasse <tests@pialasse.com> 2.0.4-7.sme
- apply locale 2017-03-25 patch

* Mon Mar 13 2017 Jean-Philipe Pialasse <tests@pialasse.com> 2.0.4-6.sme
- Add Update event to createlinks issue with last patch deleting pt-br file  [SME: 10150]

* Wed Feb 01 2017 Jean-Philipe Pialasse <tests@pialasse.com> 2.0.4-5.sme
- apply locale 2017-02-02.patch

* Tue Jun 28 2016 stephane de Labrusse <stephdl@de-labrusse.fr> 2.0.4-4.sme
- sort the IP table by uniq mac address with the last dhcp lease

* Wed Mar 09 2016 JP Pialasse <tests@pialasse.com> 2.0.4-3.sme
- apply locale 2016-03-09 patch

* Sat Sep 12 2015 stephane de Labrusse <stephdl@de-labrusse.fr> 2.0.4-2.sme
- Added smeserver-dhcpmanager-2.0.4-locale-2015-09-12.patch

* Tue Aug 18 2015 stephane de Labrusse <stephdl@de-labrusse.fr> 2.0.4-1.sme
- new tarball 2.0.4

* Tue Aug 18 2015 stephane de Labrusse <stephdl@de-labrusse.fr> 2.0.3-1.sme
- new tarball 2.0.3

* Mon Aug 17 2015 stephane de Labrusse <stephdl@de-labrusse.fr> 2.0.2-2.sme
- added locale smeserver-dhcpmanager-2.0.2-locale-2015-08-17.patch

* Thu Aug 13 2015 stephane de Labrusse <stephdl@de-labrusse.fr> 2.0.2-1.sme
- new sources in cvs

* Wed Aug 12 2015 stephane de Labrusse <stephdl@de-labrusse.fr> 2.0.1-1.sme
- Initial release to contribs9

* Wed Aug 12 2015 Stephane de Labrusse <stephdl@de-labrusse.fr> smeserver-dhcpmanager-2.0-1.sme
-Translations added
-new WebUI

* Sun May 18 2014 Stephane de Labrusse <stephdl@de-labrusse.fr> smeserver-dhcpmanager-1.5-12
- First release to sme9

* Wed Feb 05 2014 Stephane de Labrusse <stephdl@de-labrusse.fr> smeserver-dhcpmanager-1.5-11
- add default db values and change options to nmap in order to see name of computer
 
* Mon Jan 13 2014 Stephane de Labrusse <stephdl@de-labrusse.fr> smeserver-dhcpmanager-1.5-10
- english wording correction [sme:8122]
- change the nmap version to 6.25 (available in smecontribs) [sme:8120]
- add an option to remove all leases
- some subroutines added in the goal to save settings and stay on the same page (main page and connected IP)
- some menu setting box redesigned.

* Sun Jan 05 2014 Stephane de Labrusse <stephdl@de-labrusse.fr> smeserver-dhcpmanager-1.5-5
- Add a checkIP routine against wrong IP [sme:8015]
- Add a new panel to see connected IP [sme:8113]
- Add a counter of host up on the LAN (using nmap) [sme:8111]

* Sun Dec 29 2013 Stephane de Labrusse <stephdl@de-labrusse.fr> smeserver-dhcpmanager-1.5-3
- adaptation for SME Server 8.0
* Thu Dec 23 2004 Thierry Quaak <thierry@quaak.net>
- Last release of e-smith-dhcpmanager-1.5-1, thanks a lot for his work

%prep
%setup

rm -rf root/etc/e-smith/templates-custom

%build
perl createlinks
# And compile the po files for easy interpretation by I18N in server manager
for potfile in root/usr/share/smanager/lib/SrvMngr/I18N/po/*/*.pot;
do
    #echo "potfile:"$potfile
    moddir=$(dirname "$potfile")
    module=$(basename "$potfile" .pot)
	moduleLC=$(echo "$module" | tr 'A-Z' 'a-z')
    #echo "moddir:"$moddir" module:"$module" moduleLC:"$moduleLC
    for pofile in $moddir/*.po; do
        [ -e "$pofile" ] || continue
        echo "pofile:"${pofile}
        lang=$(basename "$pofile" .po)
        #echo "lang:"$lang
        install -d "${moddir}/${lang}/LC_MESSAGES"
        #mkdir -p "${moddir}/${lang}/LC_MESSAGES"
        msgfmt --check -o "${moddir}/${lang}/LC_MESSAGES/${moduleLC}.mo" "$pofile"
        echo "module:"$(find "${moddir}/${lang}" -name '*.mo')
    done
done

%install
rm -rf $RPM_BUILD_ROOT
(cd root   ; find . -depth -print | cpio -dump $RPM_BUILD_ROOT)
rm -f %{name}-%{version}-filelist
/sbin/e-smith/genfilelist $RPM_BUILD_ROOT > %{name}-%{version}-filelist
echo "%doc COPYING"  >> %{name}-%{version}-filelist

%clean
cd ..
rm -rf %{name}-%{version}

%pre

%preun

%post
true


%postun

%files -f %{name}-%{version}-filelist
%defattr(-,root,root)

