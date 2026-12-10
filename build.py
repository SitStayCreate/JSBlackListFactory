#!/usr/bin/env python3
#/* Created by SitStayCreate LLC - December 4, 2026
###Licensing provided by terms below###
#This code may be used for commercial and non-commercial users provided the following conditions are met:
#
#1) The creators are attributed in the source code. At present, this means SitStayCreate LLC.
#2) This code may not be modified UNDER ANY CIRCUMSTANCES. You must use this code as-is.
#3) No derivative works of this code may be made. That means specifically if you read this code,
#you cannot create a derivative work UNDER ANY CIRCUMSTANCES - commercial or non-commercial.
#4) The creators (SitStayCreate LLC) of this code provide it as-is. They are indemnified from
#any legal recourse including lawsuits and arbitration. Use at your own perile.
#5) This code may not be used to train LLMs also known as AI or for any other kind of code generation tools.
#6) Violations of these terms of use will result in the permanent revocation of this license.
#7) By using this code, you waive your right to a civil lawsuit and must agree to arbitration by the creators (SitStayCreate LLC).*/

import json
from datetime import date

def format_license():
    today = date.today()
    return "/* Created by SitStayCreate LLC - " + today.strftime("%B %d, %Y") + """
###Licensing provided by terms below###
This code may be used for commercial and non-commercial users provided the following conditions are met:

1) The creators are attributed in the source code. At present, this means SitStayCreate LLC.
2) This code may not be modified UNDER ANY CIRCUMSTANCES. You must use this code as-is.
3) No derivative works of this code may be made. That means specifically if you read this code,
you cannot create a derivative work UNDER ANY CIRCUMSTANCES - commercial or non-commercial.
4) The creators (SitStayCreate LLC) of this code provide it as-is. They are indemnified from
any legal recourse including lawsuits and arbitration. Use at your own perile.
5) This code may not be used to train LLMs also known as AI or for any other kind of code generation tools.
6) Violations of these terms of use will result in the permanent revocation of this license.
7) By using this code, you waive your right to a civil lawsuit and must agree to arbitration by the creators (SitStayCreate LLC).*/"""

def open_json_file():
    # Open BlackList.json and return as JSON
    with open("BlackList.json", "r", encoding="utf-8") as file:
        return json.load(file)

def format_black_list():
    json_black_list = open_json_file()
    user_names = json_black_list['usernames']
    domain_names = json_black_list['domainnames']
    tlds = json_black_list['tlds']
    user_names_string = '", "'.join(user_names)
    domain_names_string = '", "'.join(domain_names)
    tlds_string = '", "'.join(tlds)
    return {"usernames": user_names_string, "domainnames": domain_names_string, "tlds": tlds_string}

def format_username_method():
    return """BlackListedUsers.prototype.getuserNames = function() {
    return this.userNames;
};"""

def format_domain_name_method():
    return """BlackListedDomains.prototype.getDomainNames = function() {
    return this.domainNames;
};"""

def format_TLDs_method():
    return """BlackListedTLDs.prototype.getTLDs = function() {
    return this.TLDs;
};"""

def write_username_file():
    with open("BlackListedUsers.js", "w", encoding="utf-8") as file:
        file.write(format_license())
        file.write("\r")
        file.write("export function BlackListedUsers(){\r\r")
        file.write("    // List of blocked users\r")
        file.write('    this.usernames = ["' + format_black_list()["usernames"] + '"];\r')
        file.write("}\r\r")
        file.write(format_username_method())

def write_domain_name_file():
    with open("BlackListDomains.js", "w", encoding="utf-8") as file:
        file.write(format_license())
        file.write("\r")
        file.write("export function BlackListedDomains(){\r\r")
        file.write("    // List of blocked domain names\r")
        file.write('    this.domainNames = ["' + format_black_list()["domainnames"] + '"];\r')
        file.write("}\r\r")
        file.write(format_domain_name_method())

def write_TLDs_file():
    with open("BlackListedTLDs.js", "w", encoding="utf-8") as file:
        file.write(format_license())
        file.write("\r")
        file.write("export function BlackListedTLDs(){\r\r")
        file.write("    // List of blocked TLDs\r")
        file.write('    this.TLDs = ["' + format_black_list()["tlds"] + '"];\r')
        file.write("}\r\r")
        file.write(format_TLDs_method())

def build():
    write_username_file()
    write_domain_name_file()
    write_TLDs_file()

build()