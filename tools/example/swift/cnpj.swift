// -*-swift-*-
// The MIT License (MIT)
//
// Copyright (c) 2017 - Nineteen
//
// Permission is hereby granted, free of charge, to any person obtaining a copy
// of this software and associated documentation files (the "Software"), to deal
// in the Software without restriction, including without limitation the rights
// to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
// copies of the Software, and to permit persons to whom the Software is
// furnished to do so, subject to the following conditions:
//
// The above copyright notice and this permission notice shall be included in all
// copies or substantial portions of the Software.
//
// THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
// IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
// FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
// AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
// LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
// OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
// SOFTWARE.
//
// Created: 2017-06-21 by Ronaldo Faria Lima
// This file purpose: Verificação de número do CNPJ

import Foundation

class CNPJ: Checksum {
    override func calculateCheckDigits() -> Int? {
        var cnpj = data.substring(to: data.index(data.endIndex, offsetBy: -2))
        if let firstDigit = calculateCheckDigit(for: cnpj) {
            cnpj.append(String(firstDigit))
            if let secondDigit = calculateCheckDigit(for: cnpj) {
                return firstDigit * 10 + secondDigit
            }
        }
        return nil
    }

    private func calculateCheckDigit(for cnpj: String) -> Int? {
        var ckDigit = 0
        var currWeight = cnpj.characters.count % 2 + 5
        for i in cnpj.characters.indices {
            if currWeight < 2 {
                currWeight = 9
            }
            if let digit = Int(String(cnpj[i])) {
                ckDigit += digit * currWeight
            } else {
                return nil
            }
            currWeight -= 1
        }
        let remainder = ckDigit % 11
        ckDigit = remainder < 2 ? 0 : 11 - remainder
        return ckDigit
    }    
}
