// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
#ifndef _UTILS_H
#define _UTILS_H

#include <iterator>

template <typename T>
const T getIteratorFromReverseIterator(const std::reverse_iterator<T> rit) {
    T iterator_base = rit.base();
    iterator_base--;
    return iterator_base;
}

#endif
