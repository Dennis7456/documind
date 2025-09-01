import { createContext, useContext, useState } from 'react'
import { useNotification } from './NotificationContext'

const DocumentContext = createContext()

export const useDocument = () => {
  const context = useContext(DocumentContext)
  if (!context) {
    throw new Error('useDocument must be used within a DocumentProvider')
  }
  return context
}

export const DocumentProvider = ({ children }) => {
  const [documents, setDocuments] = useState([])
  const [uploading, setUploading] = useState(false)
  const [processing, setProcessing] = useState({})
  const { showSuccess, showError } = useNotification()

  const uploadDocument = async (file) => {
    setUploading(true)
    const formData = new FormData()
    formData.append('file', file)

    try {
      const response = await fetch('/api/documents/upload', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        },
        body: formData
      })

      const data = await response.json()

      if (response.ok) {
        showSuccess(`Document "${file.name}" uploaded successfully`)
        await fetchDocuments() // Refresh document list
        return { success: true, data }
      } else {
        showError(data.message || 'Upload failed')
        return { success: false, message: data.message }
      }
    } catch (error) {
      showError('Upload failed. Please try again.')
      return { success: false, message: 'Upload failed' }
    } finally {
      setUploading(false)
    }
  }

  const fetchDocuments = async () => {
    try {
      const response = await fetch('/api/documents/documents', {
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
      })

      if (response.ok) {
        const data = await response.json()
        setDocuments(data.documents || [])
      }
    } catch (error) {
      console.error('Failed to fetch documents:', error)
    }
  }

  const deleteDocument = async (filename) => {
    try {
      const response = await fetch(`/api/documents/documents/${filename}`, {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
      })

      if (response.ok) {
        showSuccess(`Document "${filename}" deleted successfully`)
        await fetchDocuments() // Refresh document list
        return { success: true }
      } else {
        const data = await response.json()
        showError(data.message || 'Delete failed')
        return { success: false }
      }
    } catch (error) {
      showError('Delete failed. Please try again.')
      return { success: false }
    }
  }

  const queryDocuments = async (question, documentIds = []) => {
    try {
      const response = await fetch('/api/ai/query', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({ 
          question, 
          document_ids: documentIds.length > 0 ? documentIds : undefined 
        })
      })

      const data = await response.json()

      if (response.ok) {
        return { success: true, data }
      } else {
        showError(data.message || 'Query failed')
        return { success: false, message: data.message }
      }
    } catch (error) {
      showError('Query failed. Please try again.')
      return { success: false, message: 'Query failed' }
    }
  }

  const value = {
    documents,
    uploading,
    processing,
    uploadDocument,
    fetchDocuments,
    deleteDocument,
    queryDocuments
  }

  return (
    <DocumentContext.Provider value={value}>
      {children}
    </DocumentContext.Provider>
  )
}

